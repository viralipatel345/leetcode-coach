"""
LeetCode Interview Coach — 8-Week CLI
  python main.py today        → daily dashboard + queue
  python main.py start NAME   → interactive 25-min coaching session
  python main.py status       → full progress overview
  python main.py problems     → list all problems
  python main.py setup        → first-time setup
"""
import sys
import time
from datetime import date, timedelta
from pathlib import Path
from typing import Optional

import typer
from dotenv import load_dotenv
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

load_dotenv(Path(__file__).parent / ".env")

import db
from coach import CoachSession
from problems_data import PHASE_NAMES

app = typer.Typer(
    help="🎯 LeetCode Interview Coach — 8-Week Program",
    add_completion=False,
)
console = Console()

# ── Helpers ────────────────────────────────────────────────────────────────────

DIFFICULTY_COLOR = {"Easy": "green", "Medium": "yellow", "Hard": "red"}
STATUS_COLOR = {
    "solved_clean": "green",
    "needed_hint": "yellow",
    "failed": "red",
    None: "dim",
}
STATUS_LABEL = {
    "solved_clean": "✅ clean",
    "needed_hint": "💡 hinted",
    "failed": "❌ failed",
    None: "·  new",
}


def fmt_elapsed(seconds: float) -> str:
    m = int(seconds) // 60
    s = int(seconds) % 60
    return f"{m:02d}:{s:02d}"


def ensure_setup() -> dict:
    db.init_db()
    state = db.get_user_state()
    if not state:
        console.print(
            Panel(
                "Welcome! Run [bold cyan]python main.py setup[/bold cyan] first "
                "to record your start date.",
                title="First Run",
                border_style="yellow",
            )
        )
        raise typer.Exit(1)
    return state


def diff_badge(difficulty: str) -> str:
    color = DIFFICULTY_COLOR.get(difficulty, "white")
    return f"[{color}]{difficulty}[/{color}]"


def collect_multiline_code() -> str:
    console.print(
        "\n[dim]Paste your Python solution, then type [bold]---[/bold] "
        "on a new line and press Enter:[/dim]"
    )
    lines: list[str] = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "---":
            break
        lines.append(line)
    return "\n".join(lines)


def ask_completion_status() -> str:
    console.print("\nHow did it go?")
    console.print("  [green]1[/green] = Solved clean (no hints needed)")
    console.print("  [yellow]2[/yellow] = Needed hints")
    console.print("  [red]3[/red] = Failed / had to look up")
    while True:
        choice = input("Choice [1/2/3]: ").strip()
        if choice == "1":
            return "solved_clean"
        if choice == "2":
            return "needed_hint"
        if choice == "3":
            return "failed"
        console.print("[dim]Please enter 1, 2, or 3.[/dim]")


# ── Dashboard helpers ──────────────────────────────────────────────────────────

def render_dashboard(state: dict) -> None:
    start_date = state["start_date"]
    day_num = db.day_offset_from_start(start_date) + 1  # 1-indexed
    phase = db.current_phase(start_date)
    phase_name = PHASE_NAMES.get(phase, f"Phase {phase}")
    streak = db.get_streak(start_date)
    summary = db.get_progress_summary()

    pct = int(100 * summary["attempted"] / summary["total_problems"]) if summary["total_problems"] else 0
    header = (
        f"[bold]Day {day_num}[/bold]  •  {phase_name}\n"
        f"[dim]{date.today().strftime('%A, %B %-d, %Y')}[/dim]\n\n"
        f"🔥 Streak: [bold yellow]{streak}[/bold yellow] day{'s' if streak != 1 else ''}  "
        f"•  Solved: [bold]{summary['clean']}/{summary['attempted']}[/bold] clean "
        f"(of {summary['total_problems']} total, {pct}% attempted)"
    )
    if summary["reviews_pending"]:
        header += f"  •  [bold red]{summary['reviews_pending']} review(s) due[/bold red]"

    console.print(Panel(header, title="[bold cyan]LeetCode Coach[/bold cyan]", border_style="cyan"))


def render_queue(queue: dict) -> None:
    reviews = queue["reviews"]
    new_problems = queue["new_problems"]

    if reviews:
        t = Table(title="📋 Due Reviews", box=box.SIMPLE_HEAD, show_header=True, header_style="bold red")
        t.add_column("Problem", style="bold")
        t.add_column("Pattern", style="dim")
        t.add_column("Diff")
        t.add_column("Last Status")
        t.add_column("Due")
        for r in reviews:
            due = r.get("next_review_date", "")
            due_label = "[bold red]TODAY[/bold red]" if due <= date.today().isoformat() else due
            t.add_row(
                r["name"],
                r["pattern"],
                diff_badge(r["difficulty"]),
                f"[{STATUS_COLOR.get(r['status'], 'white')}]{STATUS_LABEL.get(r['status'], r['status'])}[/]",
                due_label,
            )
        console.print(t)

    if new_problems:
        t = Table(title="🆕 Today's New Problems", box=box.SIMPLE_HEAD, show_header=True, header_style="bold green")
        t.add_column("#")
        t.add_column("Problem", style="bold")
        t.add_column("Pattern", style="dim")
        t.add_column("Diff")
        for i, p in enumerate(new_problems, 1):
            t.add_row(str(i), p["name"], p["pattern"], diff_badge(p["difficulty"]))
        console.print(t)
    elif not reviews:
        console.print("[dim]All problems in the current phase are done! Check 'status' for the full picture.[/dim]")

    weak = db.get_weak_patterns()
    if weak:
        lines = "  ".join(
            f"[yellow]{w['pattern']}[/yellow] [dim]{w['pct']}% clean[/dim]"
            for w in weak
        )
        console.print(f"\n⚠️  Weak spots: {lines}")

    # Quick-start tip
    if reviews or new_problems:
        first = (reviews or new_problems)[0]["name"]
        console.print(
            f'\n[dim]Start with:[/dim] [bold cyan]python main.py start "{first}"[/bold cyan]'
        )


# ── Commands ───────────────────────────────────────────────────────────────────

@app.command()
def setup(
    start: str = typer.Option(
        None, "--start", "-s",
        help="Your start date in YYYY-MM-DD (defaults to today).",
    )
):
    """First-time setup: record your 8-week start date."""
    db.init_db()
    start_date = start or date.today().isoformat()
    try:
        date.fromisoformat(start_date)
    except ValueError:
        console.print(f"[red]Invalid date: {start_date}. Use YYYY-MM-DD.[/red]")
        raise typer.Exit(1)

    db.setup_user(start_date)
    console.print(Panel(
        f"✅  Start date set to [bold]{start_date}[/bold]\n\n"
        "Run [bold cyan]python main.py today[/bold cyan] to see your first queue!",
        title="Setup Complete",
        border_style="green",
    ))


@app.command()
def today():
    """Show today's dashboard: streak, due reviews, and new problem queue."""
    state = ensure_setup()
    render_dashboard(state)
    queue = db.get_today_queue(state["start_date"])
    render_queue(queue)
    db.touch_session()


@app.command()
def start(
    problem_name: str = typer.Argument(..., help="Problem name (partial match OK)"),
    mock: bool = typer.Option(False, "--mock", help="Enable 45-min mock interview mode"),
):
    """
    Start an interactive 25-minute coaching session.

    Commands inside the session:
      hint (h)     → progressive hint (up to 3 levels)
      review (r)   → paste solution for Claude to review
      ask TEXT     → free-form question to the coach
      done (d)     → log result + aha moment, end session
      timer (t)    → show elapsed time
      help (?)     → show commands
      quit (q)     → exit without logging
    """
    state = ensure_setup()
    problem = db.find_problem(problem_name)
    if not problem:
        console.print(f'[red]Problem not found: "{problem_name}"[/red]')
        console.print("[dim]Try: python main.py problems[/dim]")
        raise typer.Exit(1)

    time_limit = 45 * 60 if mock else 25 * 60
    label = "45-min MOCK" if mock else "25-min"

    # ── Session banner ─────────────────────────────────────────────────────
    p = problem
    banner = (
        f"[bold]{p['name']}[/bold]  {diff_badge(p['difficulty'])}  "
        f"[dim]Phase {p['phase']} · {p['pattern']}[/dim]\n"
        f"[dim]{p.get('url', '')}[/dim]\n\n"
        f"⏱  {label} timer started. Good luck!\n"
        f"[dim]Commands: hint | review | ask | done | timer | quit[/dim]"
    )
    console.print(Panel(banner, title="[bold cyan]Coaching Session[/bold cyan]", border_style="cyan"))

    session = CoachSession(problem)
    start_time = time.time()
    warned_25 = False
    warned_45 = False

    while True:
        elapsed = time.time() - start_time

        # Time warnings
        if not warned_25 and elapsed >= 25 * 60:
            console.print("\n[bold yellow]⏰  25 minutes! In an interview you'd be coding.[/bold yellow]")
            warned_25 = True
        if not warned_45 and elapsed >= 45 * 60:
            console.print("\n[bold red]⏰  45 minutes! Mock interview time is up.[/bold red]")
            warned_45 = True

        try:
            raw = input(f"\n[{fmt_elapsed(elapsed)}] > ").strip()
        except (EOFError, KeyboardInterrupt):
            console.print("\n[dim]Session ended without logging.[/dim]")
            break

        if not raw:
            continue

        cmd = raw.lower()

        # ── hint ──────────────────────────────────────────────────────────
        if cmd in ("h", "hint"):
            if session.hint_count >= 3:
                console.print("[dim]All 3 hint levels used. Type 'ask' for a free-form question.[/dim]")
            else:
                session.get_hint()

        # ── review ────────────────────────────────────────────────────────
        elif cmd in ("r", "review"):
            code = collect_multiline_code()
            if code.strip():
                session.review_solution(code)
            else:
                console.print("[dim]No code entered.[/dim]")

        # ── free-form ask ─────────────────────────────────────────────────
        elif cmd.startswith("ask ") or cmd == "ask":
            question = raw[4:].strip() if cmd.startswith("ask ") else ""
            if not question:
                question = input("Question: ").strip()
            if question:
                session.ask(question)

        # ── done ──────────────────────────────────────────────────────────
        elif cmd in ("d", "done"):
            status = ask_completion_status()

            # Adjust status if hints were used but user selected "clean"
            if status == "solved_clean" and session.hint_count > 0:
                console.print(
                    f"[yellow]Note: you used {session.hint_count} hint(s). "
                    "Recording as 'needed_hint' for honest tracking.[/yellow]"
                )
                status = "needed_hint"

            aha = input("One-sentence aha moment / key mistake (Enter to skip): ").strip()
            key_mistake = ""
            if status in ("needed_hint", "failed"):
                key_mistake = input("Key mistake to remember (Enter to skip): ").strip()

            db.log_attempt(
                problem_id=p["id"],
                status=status,
                key_mistake=key_mistake,
                aha_moment=aha,
            )
            db.touch_session()

            # Show next review date
            intervals = db.REVIEW_INTERVALS.get(status, [])
            if intervals:
                next_date = (date.today() + timedelta(days=intervals[0])).strftime("%b %-d")
                console.print(
                    f"\n[green]✅ Logged![/green] "
                    f"Next review: [bold]{next_date}[/bold] "
                    f"({intervals[0]} days)"
                )
            else:
                console.print("\n[green]✅ Logged! No review needed — well done.[/green]")

            console.print(
                f"\nTotal session time: [bold]{fmt_elapsed(time.time() - start_time)}[/bold]"
            )
            break

        # ── timer ─────────────────────────────────────────────────────────
        elif cmd in ("t", "timer"):
            remaining = time_limit - elapsed
            if remaining > 0:
                console.print(
                    f"Elapsed: [bold]{fmt_elapsed(elapsed)}[/bold]  "
                    f"Remaining: [bold cyan]{fmt_elapsed(remaining)}[/bold cyan]"
                )
            else:
                console.print(f"Elapsed: [bold red]{fmt_elapsed(elapsed)}[/bold red] (over time!)")

        # ── help ──────────────────────────────────────────────────────────
        elif cmd in ("?", "help"):
            console.print(
                "  [cyan]hint[/cyan]        → next progressive hint (3 levels)\n"
                "  [cyan]review[/cyan]      → paste solution for code review\n"
                "  [cyan]ask TEXT[/cyan]    → free-form question\n"
                "  [cyan]done[/cyan]        → log result and end session\n"
                "  [cyan]timer[/cyan]       → show elapsed / remaining time\n"
                "  [cyan]quit[/cyan]        → exit without logging"
            )

        # ── quit ──────────────────────────────────────────────────────────
        elif cmd in ("q", "quit", "exit"):
            console.print("[dim]Session ended without logging.[/dim]")
            break

        else:
            console.print(f"[dim]Unknown command '{raw}'. Type 'help' for options.[/dim]")


@app.command()
def status():
    """Full progress overview: completion by pattern, spaced-rep queue, weak spots."""
    state = ensure_setup()
    phase = db.current_phase(state["start_date"])
    summary = db.get_progress_summary()
    streak = db.get_streak(state["start_date"])
    day_num = db.day_offset_from_start(state["start_date"]) + 1

    header = (
        f"Day [bold]{day_num}[/bold] of 56  •  "
        f"{PHASE_NAMES.get(phase, f'Phase {phase}')}\n"
        f"🔥 Streak: [bold yellow]{streak}[/bold yellow]  "
        f"•  [bold]{summary['clean']}[/bold] clean / "
        f"[bold]{summary['attempted']}[/bold] attempted / "
        f"[bold]{summary['total_problems']}[/bold] total"
    )
    console.print(Panel(header, title="[bold cyan]Progress Overview[/bold cyan]", border_style="cyan"))

    # Pattern breakdown
    t = Table(
        title="Pattern Breakdown",
        box=box.SIMPLE_HEAD,
        show_header=True,
        header_style="bold",
    )
    t.add_column("Pattern")
    t.add_column("Done", justify="right")
    t.add_column("Clean", justify="right")
    t.add_column("In DB", justify="right")
    t.add_column("Progress", no_wrap=True)

    for row in summary["by_pattern"]:
        attempted = row["attempted"] or 0
        clean = row["clean"] or 0
        total = row["total_in_db"]
        pct = int(100 * attempted / total) if total else 0
        bar_filled = pct // 5  # 20 chars max
        bar = "█" * bar_filled + "░" * (20 - bar_filled)
        color = "green" if pct >= 80 else ("yellow" if pct >= 40 else "dim")
        t.add_row(
            row["pattern"],
            str(attempted),
            f"[green]{clean}[/green]",
            str(total),
            f"[{color}]{bar}[/{color}] {pct}%",
        )
    console.print(t)

    # Weak spots
    weak = db.get_weak_patterns()
    if weak:
        console.print("\n[bold yellow]⚠️  Weak Patterns (prioritize these):[/bold yellow]")
        for w in weak:
            console.print(
                f"  • [yellow]{w['pattern']}[/yellow]  "
                f"{w['clean']}/{w['total']} clean ({w['pct']}%)"
            )

    # Upcoming reviews
    reviews = db.get_due_reviews()
    if reviews:
        console.print(f"\n[bold red]{len(reviews)} problem(s) due for review:[/bold red]")
        for r in reviews[:5]:
            console.print(
                f"  • {r['name']}  "
                f"[dim]{r['status']} — due {r['next_review_date']}[/dim]"
            )
        if len(reviews) > 5:
            console.print(f"  [dim]... and {len(reviews)-5} more[/dim]")


@app.command()
def problems(
    phase: Optional[int] = typer.Option(None, "--phase", "-p", help="Filter by phase (0-6)"),
    pattern: Optional[str] = typer.Option(None, "--pattern", "-t", help="Filter by pattern name"),
):
    """List problems, optionally filtered by phase or pattern."""
    db.init_db()
    rows = db.list_all_problems(phase=phase, pattern=pattern)
    if not rows:
        console.print("[dim]No problems match the filter.[/dim]")
        return

    t = Table(box=box.SIMPLE_HEAD, show_header=True, header_style="bold")
    t.add_column("Phase", justify="center")
    t.add_column("Problem", style="bold")
    t.add_column("Pattern", style="dim")
    t.add_column("Diff")
    t.add_column("Status")
    t.add_column("Review")

    for r in rows:
        s = r.get("last_status")
        review = r.get("next_review_date") or ""
        today = date.today().isoformat()
        review_label = (
            f"[bold red]{review}[/bold red]" if review and review <= today
            else f"[dim]{review}[/dim]" if review
            else ""
        )
        phase_label = PHASE_NAMES.get(r["phase"], str(r["phase"])).split(":")[0].strip()
        t.add_row(
            f"[dim]{phase_label}[/dim]",
            r["name"],
            r["pattern"],
            diff_badge(r["difficulty"]),
            f"[{STATUS_COLOR.get(s, 'dim')}]{STATUS_LABEL.get(s, '·  new')}[/]",
            review_label,
        )

    console.print(t)
    console.print(f"[dim]{len(rows)} problem(s)[/dim]")


@app.command()
def mock():
    """
    Start a 45-min mock interview: pick 2 random unseen Medium problems.
    You'll get no hints by default — simulate a real interview.
    """
    state = ensure_setup()
    # Pull 2 random unseen Mediums from anywhere in the DB
    import random
    with db.get_db() as conn:
        rows = conn.execute("""
            SELECT p.id, p.name, p.pattern, p.difficulty, p.url, p.phase
            FROM problems p
            WHERE p.difficulty = 'Medium'
              AND p.id NOT IN (SELECT DISTINCT problem_id FROM attempts)
            ORDER BY RANDOM()
            LIMIT 2
        """).fetchall()
        problems_set = [dict(r) for r in rows]

    if len(problems_set) < 2:
        console.print(
            "[yellow]Fewer than 2 unseen Medium problems remain. "
            "Great work! Use 'start' to revisit any problem.[/yellow]"
        )
        raise typer.Exit(0)

    names = " + ".join(f"[bold]{p['name']}[/bold]" for p in problems_set)
    console.print(Panel(
        f"🎤 Mock Interview Mode\n\n"
        f"Problems: {names}\n\n"
        f"⏱  45 minutes total. No hints unless you explicitly ask.\n"
        f"Solve problem 1 first, then problem 2.\n\n"
        f"[dim]Starting session for: {problems_set[0]['name']}[/dim]",
        title="[bold red]Mock Interview[/bold red]",
        border_style="red",
    ))

    input("Press Enter when ready...")
    for p in problems_set:
        typer.echo()
        console.print(f"[bold cyan]━━ Problem: {p['name']} ━━[/bold cyan]  {diff_badge(p['difficulty'])}")
        console.print(f"[dim]{p.get('url', '')}[/dim]\n")

    # Drop into a 45-min session on problem 1 (user can manually start problem 2 after)
    p1_name = problems_set[0]["name"]
    console.print(f"\n[dim]Starting timer for: {p1_name}[/dim]")
    # Re-invoke start command logic via typer
    typer.echo()
    start(problem_name=p1_name, mock=True)


if __name__ == "__main__":
    app()

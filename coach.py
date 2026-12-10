"""
Claude-powered coaching: Socratic hints + Java-to-Python code review.
Uses claude-opus-4-6 with adaptive thinking and streaming.
"""
import os
import sys
from pathlib import Path
from typing import Optional

import anthropic
from rich.console import Console
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

console = Console()
MODEL = "claude-opus-4-6"

HINT_DESCRIPTIONS = {
    1: "Pattern / data-structure nudge — what category of problem is this? What data structure fits?",
    2: "Approach / key invariant — what is the core insight that makes this solvable?",
    3: "Pseudocode walkthrough — step-by-step algorithm (no actual code).",
}

SYSTEM_PROMPT_TEMPLATE = """\
You are an expert LeetCode interview coach. The user is a strong Java developer \
actively switching to Python for coding interviews. Your role is to guide them \
Socratically — NEVER give a complete, runnable solution unless they have already \
submitted one for review.

━━━━ CURRENT PROBLEM ━━━━
Name        : {name}
Difficulty  : {difficulty}
Pattern     : {pattern}
LeetCode    : {url}

━━━━ HINT PROTOCOL ━━━━
Level 1 → Data-structure nudge: steer toward the right container/approach category.
Level 2 → Approach/invariant: reveal the key insight or loop invariant.
Level 3 → Pseudocode only: outline the algorithm in plain English, no code.
If asked for a hint beyond level 3, just re-explain level 3 in more detail.

━━━━ CODE REVIEW PROTOCOL ━━━━
When reviewing a Python solution, cover ALL four areas:
1. Time & space complexity (with reasoning).
2. Edge cases the user may have missed.
3. Java-isms to fix — flag and show the idiomatic Python alternative.
   Common Java-isms: manual index loops (use enumerate/zip), new HashMap() \
style, [[0]*n]*m shallow-copy trap, verbose conditionals, not using list \
comprehensions, not using collections.defaultdict/Counter, manual min/max loops.
4. Overall verdict: clean / small tweaks needed / significant issues.

━━━━ TONE ━━━━
Be concise, encouraging, and specific. The user is on a 25-minute timer.
"""


def _get_client() -> anthropic.Anthropic:
    key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not key:
        console.print(
            "\n[bold red]No ANTHROPIC_API_KEY found.[/bold red]\n"
            "Create ~/leetcode-coach/.env with:\n"
            "  ANTHROPIC_API_KEY=sk-ant-...\n"
            "(Copy .env.example as a starting point.)"
        )
        sys.exit(1)
    return anthropic.Anthropic(api_key=key)


class CoachSession:
    """Maintains per-problem conversation history for progressive hints & review."""

    def __init__(self, problem: dict):
        self.problem = problem
        self.hint_count = 0
        self.messages: list[dict] = []
        self._client: Optional[anthropic.Anthropic] = None

    @property
    def client(self) -> anthropic.Anthropic:
        if self._client is None:
            self._client = _get_client()
        return self._client

    def _system(self) -> str:
        p = self.problem
        return SYSTEM_PROMPT_TEMPLATE.format(
            name=p.get("name", "Unknown"),
            difficulty=p.get("difficulty", "?"),
            pattern=p.get("pattern", "?"),
            url=p.get("url", "https://leetcode.com"),
        )

    def _stream(self, user_msg: str) -> str:
        """Append user_msg to history, stream Claude's reply, return full text."""
        self.messages.append({"role": "user", "content": user_msg})
        full_text = ""
        try:
            with self.client.messages.stream(
                model=MODEL,
                max_tokens=2048,
                thinking={"type": "adaptive"},
                system=self._system(),
                messages=self.messages,
            ) as stream:
                for chunk in stream.text_stream:
                    print(chunk, end="", flush=True)
                    full_text += chunk
            print()  # trailing newline after stream ends
        except anthropic.AuthenticationError:
            console.print("\n[red]Authentication failed — check your ANTHROPIC_API_KEY.[/red]")
        except anthropic.RateLimitError:
            console.print("\n[yellow]Rate limited. Wait a moment and try again.[/yellow]")
        except anthropic.APIStatusError as e:
            console.print(f"\n[red]API error ({e.status_code}): {e.message}[/red]")

        if full_text:
            self.messages.append({"role": "assistant", "content": full_text})
        return full_text

    def get_hint(self) -> str:
        self.hint_count += 1
        level = min(self.hint_count, 3)
        desc = HINT_DESCRIPTIONS[level]
        msg = f"I need hint #{level}: {desc}"
        console.print(f"\n[bold cyan]━━ Hint {level}/3 ━━[/bold cyan]")
        return self._stream(msg)

    def review_solution(self, code: str) -> str:
        msg = (
            "Please review my Python solution:\n\n"
            f"```python\n{code.strip()}\n```\n\n"
            "Cover all four review areas: complexity, edge cases, Java-isms, and overall verdict."
        )
        console.print("\n[bold cyan]━━ Solution Review ━━[/bold cyan]")
        return self._stream(msg)

    def ask(self, question: str) -> str:
        """Free-form question during a session (e.g. 'why does this TLE?')."""
        console.print("\n[bold cyan]━━ Coach ━━[/bold cyan]")
        return self._stream(question)

"""
SQLite database layer — all persistence lives here.
"""
import sqlite3
from contextlib import contextmanager
from datetime import date, timedelta
from pathlib import Path
from typing import Optional

from problems_data import PROBLEMS, PHASE_DAY_RANGES

DB_PATH = Path(__file__).parent / "data" / "tracker.db"

REVIEW_INTERVALS = {
    "failed": [3, 10],      # review in 3 days, then 10 days
    "needed_hint": [3, 10],
    "solved_clean": [],     # no review needed
}


@contextmanager
def get_db():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    with get_db() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS problems (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT UNIQUE NOT NULL,
                pattern     TEXT NOT NULL,
                difficulty  TEXT NOT NULL,
                phase       INTEGER NOT NULL,
                ord         INTEGER NOT NULL,
                url         TEXT
            );

            CREATE TABLE IF NOT EXISTS attempts (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                problem_id      INTEGER NOT NULL,
                status          TEXT NOT NULL,
                key_mistake     TEXT,
                aha_moment      TEXT,
                attempted_at    TEXT NOT NULL,
                next_review_date TEXT,
                review_count    INTEGER DEFAULT 0,
                FOREIGN KEY (problem_id) REFERENCES problems(id)
            );

            CREATE TABLE IF NOT EXISTS user_state (
                id              INTEGER PRIMARY KEY CHECK(id = 1),
                start_date      TEXT NOT NULL,
                last_session_date TEXT
            );
        """)
        # Seed problems (upsert by name)
        for p in PROBLEMS:
            conn.execute("""
                INSERT INTO problems (name, pattern, difficulty, phase, ord, url)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(name) DO UPDATE SET
                    pattern=excluded.pattern,
                    difficulty=excluded.difficulty,
                    phase=excluded.phase,
                    ord=excluded.ord,
                    url=excluded.url
            """, (p["name"], p["pattern"], p["difficulty"], p["phase"], p["order"], p.get("url")))


def is_setup() -> bool:
    with get_db() as conn:
        row = conn.execute("SELECT id FROM user_state WHERE id = 1").fetchone()
        return row is not None


def setup_user(start_date: str) -> None:
    with get_db() as conn:
        conn.execute("""
            INSERT INTO user_state (id, start_date) VALUES (1, ?)
            ON CONFLICT(id) DO UPDATE SET start_date = excluded.start_date
        """, (start_date,))


def get_user_state() -> Optional[dict]:
    with get_db() as conn:
        row = conn.execute("SELECT * FROM user_state WHERE id = 1").fetchone()
        return dict(row) if row else None


def touch_session() -> None:
    today = date.today().isoformat()
    with get_db() as conn:
        conn.execute("UPDATE user_state SET last_session_date = ? WHERE id = 1", (today,))


def current_phase(start_date: str) -> int:
    start = date.fromisoformat(start_date)
    day_offset = (date.today() - start).days
    for phase, (lo, hi) in PHASE_DAY_RANGES.items():
        if lo <= day_offset <= hi:
            return phase
    return 6


def day_offset_from_start(start_date: str) -> int:
    return (date.today() - date.fromisoformat(start_date)).days


def get_due_reviews() -> list[dict]:
    today = date.today().isoformat()
    with get_db() as conn:
        rows = conn.execute("""
            SELECT p.id, p.name, p.pattern, p.difficulty, p.url,
                   a.status, a.review_count, a.next_review_date, a.id as attempt_id
            FROM attempts a
            JOIN problems p ON a.problem_id = p.id
            WHERE a.next_review_date IS NOT NULL
              AND a.next_review_date <= ?
            ORDER BY a.next_review_date ASC
        """, (today,)).fetchall()
        return [dict(r) for r in rows]


def get_new_problems_for_phase(phase: int, limit: int = 5) -> list[dict]:
    """Return problems in the given phase not yet attempted."""
    with get_db() as conn:
        rows = conn.execute("""
            SELECT p.id, p.name, p.pattern, p.difficulty, p.url, p.phase
            FROM problems p
            WHERE p.phase = ?
              AND p.id NOT IN (SELECT DISTINCT problem_id FROM attempts)
            ORDER BY p.ord ASC
            LIMIT ?
        """, (phase, limit)).fetchall()
        return [dict(r) for r in rows]


def get_today_queue(start_date: str) -> dict:
    phase = current_phase(start_date)
    reviews = get_due_reviews()
    daily_new_limit = 3
    new_problems = get_new_problems_for_phase(phase, limit=daily_new_limit)
    return {
        "phase": phase,
        "reviews": reviews,
        "new_problems": new_problems,
    }


def find_problem(name_or_partial: str) -> Optional[dict]:
    """Case-insensitive partial match on problem name."""
    with get_db() as conn:
        # Exact match first
        row = conn.execute(
            "SELECT * FROM problems WHERE lower(name) = lower(?)", (name_or_partial,)
        ).fetchone()
        if row:
            return dict(row)
        # Partial match
        row = conn.execute(
            "SELECT * FROM problems WHERE lower(name) LIKE lower(?) LIMIT 1",
            (f"%{name_or_partial}%",)
        ).fetchone()
        return dict(row) if row else None


def log_attempt(
    problem_id: int,
    status: str,
    key_mistake: str = "",
    aha_moment: str = "",
    existing_attempt_id: Optional[int] = None,
) -> None:
    today = date.today().isoformat()
    intervals = REVIEW_INTERVALS.get(status, [])

    with get_db() as conn:
        # Check if there's already an attempt for this problem today
        existing = conn.execute("""
            SELECT id, review_count FROM attempts
            WHERE problem_id = ? AND DATE(attempted_at) = ?
            ORDER BY id DESC LIMIT 1
        """, (problem_id, today)).fetchone()

        if existing:
            review_count = existing["review_count"]
            # Determine next review date based on how many times we've seen this
            if review_count < len(intervals):
                next_review = (date.today() + timedelta(days=intervals[review_count])).isoformat()
            else:
                next_review = None
            conn.execute("""
                UPDATE attempts
                SET status = ?, key_mistake = ?, aha_moment = ?,
                    next_review_date = ?, review_count = ?
                WHERE id = ?
            """, (status, key_mistake, aha_moment, next_review, review_count + 1 if next_review else review_count, existing["id"]))
        else:
            # Check total prior attempts to determine review interval index
            prior = conn.execute(
                "SELECT COUNT(*) as cnt FROM attempts WHERE problem_id = ?", (problem_id,)
            ).fetchone()["cnt"]
            if prior < len(intervals):
                next_review = (date.today() + timedelta(days=intervals[prior])).isoformat()
            else:
                next_review = None
            conn.execute("""
                INSERT INTO attempts (problem_id, status, key_mistake, aha_moment,
                                      attempted_at, next_review_date, review_count)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (problem_id, status, key_mistake, aha_moment, today, next_review, prior + 1))


def get_streak(start_date: str) -> int:
    with get_db() as conn:
        rows = conn.execute("""
            SELECT DISTINCT DATE(attempted_at) as day
            FROM attempts
            ORDER BY day DESC
        """).fetchall()

    if not rows:
        return 0

    days = [row["day"] for row in rows]
    streak = 0
    check = date.today()
    for d in days:
        d_date = date.fromisoformat(d)
        if d_date == check or d_date == check - timedelta(days=1):
            streak += 1
            check = d_date - timedelta(days=1)
        elif d_date < check - timedelta(days=1):
            break
    return streak


def get_weak_patterns(top_n: int = 3) -> list[dict]:
    """Return patterns with the worst clean-solve rate (min 2 attempts)."""
    with get_db() as conn:
        rows = conn.execute("""
            SELECT p.pattern,
                   COUNT(*) as total,
                   SUM(CASE WHEN a.status = 'solved_clean' THEN 1 ELSE 0 END) as clean
            FROM attempts a
            JOIN problems p ON a.problem_id = p.id
            GROUP BY p.pattern
            HAVING total >= 2
            ORDER BY (CAST(clean AS REAL) / total) ASC
            LIMIT ?
        """, (top_n,)).fetchall()
        return [{"pattern": r["pattern"], "total": r["total"],
                 "clean": r["clean"],
                 "pct": int(100 * r["clean"] / r["total"])} for r in rows]


def get_progress_summary() -> dict:
    with get_db() as conn:
        total_problems = conn.execute("SELECT COUNT(*) as n FROM problems").fetchone()["n"]
        attempted = conn.execute(
            "SELECT COUNT(DISTINCT problem_id) as n FROM attempts"
        ).fetchone()["n"]
        clean = conn.execute(
            "SELECT COUNT(DISTINCT problem_id) as n FROM attempts WHERE status = 'solved_clean'"
        ).fetchone()["n"]
        reviews_pending = conn.execute("""
            SELECT COUNT(*) as n FROM attempts
            WHERE next_review_date IS NOT NULL
              AND next_review_date <= ?
        """, (date.today().isoformat(),)).fetchone()["n"]

        by_pattern = conn.execute("""
            SELECT p.pattern,
                   COUNT(DISTINCT p.id) as total_in_db,
                   COUNT(DISTINCT a.problem_id) as attempted,
                   SUM(CASE WHEN a.status = 'solved_clean' THEN 1 ELSE 0 END) as clean
            FROM problems p
            LEFT JOIN attempts a ON a.problem_id = p.id
            GROUP BY p.pattern
            ORDER BY p.phase, p.ord
        """).fetchall()

    return {
        "total_problems": total_problems,
        "attempted": attempted,
        "clean": clean,
        "reviews_pending": reviews_pending,
        "by_pattern": [dict(r) for r in by_pattern],
    }


def list_all_problems(phase: Optional[int] = None, pattern: Optional[str] = None) -> list[dict]:
    with get_db() as conn:
        clauses, params = [], []
        if phase is not None:
            clauses.append("p.phase = ?")
            params.append(phase)
        if pattern:
            clauses.append("lower(p.pattern) LIKE lower(?)")
            params.append(f"%{pattern}%")
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        rows = conn.execute(f"""
            SELECT p.*, a.status as last_status, a.next_review_date
            FROM problems p
            LEFT JOIN (
                SELECT problem_id, status, next_review_date,
                       ROW_NUMBER() OVER (PARTITION BY problem_id ORDER BY id DESC) as rn
                FROM attempts
            ) a ON a.problem_id = p.id AND a.rn = 1
            {where}
            ORDER BY p.phase, p.ord
        """, params).fetchall()
        return [dict(r) for r in rows]

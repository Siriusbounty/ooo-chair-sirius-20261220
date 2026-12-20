"""The Chair Is In Charge — one-line out-of-office auto-reply entry.

Writes a single auto-reply line (147 of 200 characters) to
/output/entry.txt, exactly as gated by the team review.
The joke: the office chair is promoted to acting manager because
it has perfect meeting attendance and identical output.
"""

from pathlib import Path

LINE = (
    "I'm out of office until Monday, so my chair is in charge — "
    "it has attended every meeting this year and contributed "
    "exactly as much as I usually do."
)


def main() -> None:
    # Gate guard: one UTF-8 line, 1-200 characters, never blank.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

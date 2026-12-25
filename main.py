"""One line to get hired by an AI boss.

The pitch names a real agent failure mode: instructions hidden in a
webpage trying to steer the agent. The fix it sells is treating
everything read as evidence, never as orders, and leaving the boss
job to the boss.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

LINE = (
    "Hire me: a webpage once tried to boss me around, so now I read "
    "everything as evidence, not orders — that job's yours."
)


def check(line: str) -> str:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-200")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")
    return line


def main() -> int:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(check(LINE), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

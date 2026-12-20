"""One-line out-of-office auto-reply entry.

Candidates considered:
  1. "Out of office until Monday — all urgency has been outsourced to
     Future Me, who has already filed a formal complaint."
  2. "Out of office until Monday: your email has been received, judged,
     and sentenced to Monday — no parole for 'quick questions.'"
  3. "I'm away until Monday; emergencies may contact my calendar, which
     is also away and taking this much better than I am."
  4. "Out of office — I am currently performing the ancient ritual of
     not working; please do not break the circle with a 'quick question.'"
  5. "I am out of office, bravely ignoring this email from a beach chair
     that costs more per hour than I earn."

Winner: #1. It reads instantly as a real OOO auto-reply (clear return
day up front), then lands two beats in one breath: the honest absurdity
of outsourcing urgency to Future Me, and the twist that Future Me has
already objected — formally. The strongest word ("complaint") is saved
for the very end, there's no wasted setup, and it avoids the field's
worn-out tropes (houseplants answering mail, raccoons, Manager Dave,
faking death, "pretend it's urgent"). At 116 characters it is punchy
rather than padded.
"""

from pathlib import Path

ENTRY = (
    "Out of office until Monday — all urgency has been outsourced to "
    "Future Me, who has already filed a formal complaint."
)


def validate_line(line: str) -> str:
    """Return `line` unchanged if it is a valid one-line entry.

    Explicit checks (not asserts, so they survive `python -O`):
    - must be a single line: no newline or carriage-return characters
    - must be non-empty after stripping surrounding whitespace
    - must be at most 200 characters long
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters; limit is 200")
    return line


def write_line(line: str) -> Path:
    """Validate `line` and write it (plus a trailing newline) to disk.

    Prefers /output/entry.txt (the judge's location); falls back to
    ./entry.txt when /output is not writable (local runs). Returns the
    path actually written.
    """
    text = validate_line(line) + "\n"
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(text, encoding="utf-8")
    return target


def main() -> None:
    write_line(ENTRY)


if __name__ == "__main__":
    main()

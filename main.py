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


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 200, len(ENTRY)
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

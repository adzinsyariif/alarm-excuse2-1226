#!/usr/bin/env python3
"""Write the alarm clock's excuse note to /output/entry.txt.

Candidates considered:
- I screamed at 7:00 sharp; he slapped me silent, rolled over, and
  promoted the snooze button to manager.
- I rang at seven; he hit snooze until my beep sounded less like an
  alarm and more like a cry for help.
- Excuse him: I rang on time, he snoozed in installments, and somehow
  I'm the one writing paperwork for his nap.
- I could have rung louder, but after years of being slapped, I decided
  today we would both be late out of solidarity.
The bribe version below won: the clock owns the blame, the snooze
negotiation is concrete, and the payoff is emotional, not a stock pun.
"""

from pathlib import Path

LINE = (
    "Please excuse him, this one's on me: I rang at 7:00, he bribed me "
    "nine times with 'five more minutes,' I took every one — nobody else "
    "begs me to stay."
)


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

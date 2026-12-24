"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Gate: /output/entry.txt, UTF-8, 1-160 characters.
"""

import os

ENTRY = "I did ring at 6:30; you snoozed me nine times and called me 'five more minutes' like that was my name, so I took the hint and retired mid-beep."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

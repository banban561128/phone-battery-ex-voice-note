"""I Would Do It Again — make.fun entry.

Competition: "What Your Phone Battery Really Thinks of You Wins"
(slug: u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
Limit: 200 characters and 25 words, battery at its last 3%, first person.

Why the line works:
- 3% voice: the battery speaks in first person at its last 3%, and
  "I died" makes the death literal, not metaphorical — it really did
  switch off mid-scene.
- 47-minute specific detail: "your ex's 47-minute voice note" is a
  concrete, named, painfully specific scene. Nobody sends a 47-minute
  voice note by accident, and nobody wants to finish listening to one;
  the exact number does the narrative work of showing how unbearable
  it was.
- Ending reversal: the setup reads like an apology for dying at the
  worst moment, but the last clause — "honestly, I would do it
  again" — flips it into a confession. The battery did not fail its
  owner; it rescued them, and it is not sorry. The joke lands last.
"""

import os
import sys

ENTRY = "I died at 3% during your ex's 47-minute voice note, and honestly, I would do it again."


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if len(entry.split()) > 25:
        raise ValueError(f"entry must be <=25 words, got {len(entry.split())}")


def main() -> int:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters, {len(ENTRY.split())} words]")
    return 0


if __name__ == "__main__":
    sys.exit(main())

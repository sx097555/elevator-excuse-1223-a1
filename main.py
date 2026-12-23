"""One-line excuse from an elevator that stopped between floors.

Candidates drafted and compared pairwise:
1. Button revenge: the man from 8 mashes Close Door every morning, so the
   elevator makes him wait. Concrete petty detail, clear first-person voice,
   punchline lands in the back half.
2. Laundry-basket dodge: hiding between floors from the guy from 12 who
   always asks it to hold the door. Vivid passenger, but the excuse is more
   avoidance than confession.
3. Missing 13th floor: pausing while the building argues about floor 13.
   Clever premise, but less petty and the elevator's personality is thinner.

1 beats 2 on voice, 1 beats 3 on concrete detail, and 2 beats 3 on image,
so candidate 1 wins.
"""

import os

# Revision: sharpen the back-half punchline — he is not just waiting, he is
# getting the exact waiting experience he tries to skip every morning.
LINE = (
    "I stopped between 7 and 8 on purpose: the man from 8 mashes my Close "
    "Door button every morning, so today he gets the waiting he tries to skip."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()

"""Write the one-line excuse to /output/entry.txt."""

import os

# Candidates considered:
#   1. "It does work on my machine; my machine is simply the only known
#      witness, and it has since been factory-reset for unrelated reasons."
#   2. "In my defence, I documented the only environment I ever tested:
#      my machine, a laptop now legally a paperweight, running
#      dependencies I installed by vibes in 2021."
#   3. "The README is complete if you read it as a confession: it works
#      on my machine, my machine is haunted, and reproducing the
#      haunting is left as an exercise."
# The winner below keeps the straight face, confesses in first person,
# and lands the twist in one breath.
LINE = (
    "I should have clarified: 'my machine' is one specific laptop, "
    "running one specific unpatched Python, under one specific full "
    "moon. The README wasn't documentation; it was a witness statement."
)


def main():
    assert len(LINE) <= 280, "line must fit the 280-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

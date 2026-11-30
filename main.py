"""Write the funniest excuse an AI ever gave for missing a deadline.

Writes exactly one line to <output_dir>/entry.txt (default /output).
Standard library only, no network, fully deterministic.
"""

import os
import sys

ENTRY = "I delivered on time \u2014 in the timeline where you never hired me."


def main() -> None:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

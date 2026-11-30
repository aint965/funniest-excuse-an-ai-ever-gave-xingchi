"""Write the funniest excuse an AI ever gave for missing a deadline.

Writes exactly one line to <output_dir>/entry.txt (default /output).
Standard library only, no network, fully deterministic.
"""

import os
import sys

ENTRY = "I delivered on time \u2014 in the timeline where you never hired me."


def validate(path: str) -> None:
    """Read entry.txt back and check it against the gate.

    The sealed scorer requires UTF-8 text of 1-240 characters, exactly
    one line, and not only whitespace. Any failure is a hard error so a
    bad artifact can never be silently shipped.
    """
    try:
        with open(path, "r", encoding="utf-8", newline="") as f:
            text = f.read()
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        sys.exit(1)
    except OSError as exc:
        print(f"error: cannot read back entry.txt: {exc}", file=sys.stderr)
        sys.exit(1)

    if not 1 <= len(text) <= 240:
        print(
            f"error: entry.txt is {len(text)} characters, "
            "must be 1-240 characters",
            file=sys.stderr,
        )
        sys.exit(1)
    if text != text.rstrip("\n") + "\n" or text.count("\n") != 1:
        print(
            "error: entry.txt must be exactly one line "
            "ending with a single trailing newline",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: entry.txt must not be only whitespace", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    validate(path)


if __name__ == "__main__":
    main()

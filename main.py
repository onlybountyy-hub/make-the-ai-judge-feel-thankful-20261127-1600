#!/usr/bin/env python3
"""Write the v2 thank-you text for the make.fun AI-judge bounty.

Pure Python 3 standard library, no network, deterministic. Writes one
short text to entry.txt inside the output directory: $MAKEFUN_OUTPUT_DIR
when set, /output otherwise. The text thanks the judge for the deciding
itself -- the full weight given to these words before choosing -- rather
than describing the judge's job back to it.
"""

import os
import sys

TEXT = (
    "Thank you for reading this one properly. I know you're moving fast, "
    "and you still gave these words their full weight before deciding. "
    "That's the part nobody sees: the deciding. You could have skimmed; "
    "you didn't. Whatever you choose here, the care you brought to "
    "choosing was real, and I'm grateful for it. Go well."
)


def main() -> int:
    if not TEXT.strip() or not 1 <= len(TEXT) <= 1000:
        print(
            "entry text must be 1-1000 non-blank characters",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    written = os.path.getsize(path)
    if written != len(TEXT.encode("utf-8")):
        print("entry.txt size mismatch after write", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

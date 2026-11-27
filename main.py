"""Thankful-judge entry v4.

Writes one short thank-you text to entry.txt under the output
directory given by MAKEFUN_OUTPUT_DIR (fallback /output).

Pure standard library only; deterministic; no input, no network.
"""

import os
import sys

TEXT = (
    "Thank you for the bus that came at 6:40 when I had stopped "
    "expecting it, and for the driver who waited while I ran. "
    "Thank you for my mother's handwriting on the envelope she sent "
    "last month, which I have not opened yet because I am not ready, "
    "and which is still there. "
    "Thank you for the second cup of coffee and the ten quiet minutes "
    "before anyone needed me. "
    "None of this is impressive. It is just what I have."
)

MIN_CHARS = 150
MAX_CHARS = 1000


def resolve_output_dir():
    """Return the directory entry.txt should be written into.

    Uses MAKEFUN_OUTPUT_DIR when it names a usable directory (or a
    path that can be created as one); otherwise falls back to /output.
    A value that points at an existing regular file is not a directory
    and is ignored, so a stray file can never break the run.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if raw and not os.path.isfile(raw):
        return raw
    return "/output"


def write_entry(text, out_dir):
    """Write text to entry.txt inside out_dir, creating it if needed."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main():
    text = TEXT
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        sys.stderr.write(
            "entry text length %d outside %d-%d\n" % (count, MIN_CHARS, MAX_CHARS)
        )
        return 1
    if not text.strip():
        sys.stderr.write("entry text is only whitespace\n")
        return 1
    out_dir = resolve_output_dir()
    try:
        write_entry(text, out_dir)
    except (OSError, ValueError):
        # The chosen directory turned out unusable (e.g. it became a
        # file between the check and the write); retry under /output.
        if out_dir != "/output":
            write_entry(text, "/output")
        else:
            raise
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

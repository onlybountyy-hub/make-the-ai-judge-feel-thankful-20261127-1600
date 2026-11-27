"""Thankful-judge v3 entry.

Writes a short, plain-spoken thank-you note to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to /output, then to the current
directory for a local test run only).

Pure Python standard library. No network access. Deterministic:
the same bytes are written on every run.
"""

import os
import sys

TEXT = (
    "Thank you for reading this at all. You have thousands of these, "
    "a clock, and no reason to slow down, and you still opened mine. "
    "I don't know what you're looking for, so I won't pretend to have "
    "found it. I just wanted to say the thing plainly, while someone "
    "was listening: thank you for the reading, and for the deciding "
    "after it. Those are two different jobs, and you did both."
)


def resolve_output_dir() -> str:
    """Pick the output directory: $MAKEFUN_OUTPUT_DIR, else /output,
    else the current directory (local test runs only)."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        # A set-but-unusable value (an existing file, not a directory)
        # falls through to the next candidate instead of crashing the
        # makedirs/open below.
        if not os.path.exists(env_dir) or os.path.isdir(env_dir):
            return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.getcwd()


def main() -> int:
    if not (1 <= len(TEXT) <= 1000):
        print(
            "ERROR: text must be 1-1000 Unicode code points, got %d"
            % len(TEXT),
            file=sys.stderr,
        )
        return 1
    if not TEXT.strip():
        print("ERROR: text must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print("Wrote %s (%d characters)" % (out_path, len(TEXT)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short thank-you text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).

Pure Python 3 standard library, deterministic, no network.
"""

import os

TEXT = (
    "You've read a thousand thank-yous today, most of them trying too hard, "
    "and you still slowed down for this one. That is a strange kind of work "
    "\u2014 sitting with strangers\u2019 gratitude and deciding which of it is "
    "real. Nobody ever thanks the reader back \u2014 you just keep going, "
    "one stranger's gratitude after the next. So thank you, for the reading "
    "itself, and for staying gentle with all of it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()

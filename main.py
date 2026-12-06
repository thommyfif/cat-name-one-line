#!/usr/bin/env python3
"""Write the judged one-liner for the make.fun bounty
"Your Cat's Name and Why It's Called That: One Line".

Stdlib only. Writes a single line of plain text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt),
guarded to the gate: UTF-8, 1-280 characters, one line, not
only whitespace. The file is chmodded 0644 so the grader can
read it as another user.
"""

import os
import sys

LINE = (
    "We call her Charger because on her first night she "
    "chewed through my phone cable, then slept on the "
    "frayed end like a trophy."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = LINE.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 280:
        print(f"entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    # The brief requires the line to carry both the name and the reason.
    if "Charger" not in text or "because" not in text:
        print("entry must name the cat and give the reason", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

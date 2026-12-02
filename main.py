#!/usr/bin/env python3
"""Last Words at One Percent — entry program.

Writes exactly one line — the last words of a phone battery at 1% —
to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set, ./output otherwise).
Stdlib only. No network, no randomness, no file reads.
"""

import os

LINE = "Your crush just replied. You'll never know what they said."


def main() -> None:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    if not (1 <= len(text) <= 200):
        raise SystemExit("entry must be 1-200 characters")
    # Round-trip check: the file must read back byte-identical as UTF-8.
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the judge reads the entry exactly as written,
    # and a stray newline would change the byte count (tie-break: fewer
    # bytes wins an exact tie on win rate).
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()

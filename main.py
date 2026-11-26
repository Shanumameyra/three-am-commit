#!/usr/bin/env python3
"""The 3AM Commit Message — make.fun one-liner entry.

Writes a single original git commit message (max 139 characters) to
/output/entry.txt. The grader mounts the repo read-only, so this program
never writes inside the repo: the only write target is the output path
given by OUTPUT_PATH (default /output/entry.txt), guarded so a failure
there cannot crash the run.

Gate enforced here, mirroring the bounty spec: UTF-8 text, 1-139
characters, a single line, not only whitespace.
"""

import os
import sys

ENTRY = (
    "fix: the tests pass now. i do not know why. i will never know why. "
    "please do not ask me why, it is 3am and the code is scared too"
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 139):
        print(f"entry length {len(text)} out of range 1-139", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    try:
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError as exc:
        # Read-only repo / unwritable output dir must not crash the run.
        print(f"could not write {out_path}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""One-Line Tech Roast — make.fun program/v1 entry.

Writes one original roast line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or an output/ directory beside this file when the variable is
unset). Deterministic: no network, no model calls, no randomness,
no clock. Exits 0.
"""

import os
import sys

ROAST = (
    "The AI swore it never hallucinates, then cited a paper it wrote "
    "in a dream and peer-reviewed with its own imagination."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        # Grader always sets MAKEFUN_OUTPUT_DIR; local runs fall back
        # to an output/ directory beside this file.
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ROAST.encode("utf-8")
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        if f.read() != data:
            print("entry.txt verification failed", file=sys.stderr)
            return 1
    print(ROAST)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""The Office One-Liner Open — make.fun entry.

Writes one original joke about office life to /output/entry.txt.
Standard library only, fully deterministic: the same joke every run.
The gate requires UTF-8 text of 1 to 280 characters, non-blank.
"""

import os
import sys

JOKE = (
    "The boss said we're a family here. So I asked HR if family gets "
    "overtime \u2014 and suddenly we're \u201ca team\u201d again."
)


def main() -> int:
    text = JOKE.strip()
    if not text or len(text) > 280:
        print(f"gate check failed: {len(text)} characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

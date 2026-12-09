"""The Couch Offers Better Terms — one line for make.fun bounty u-pad1221-the-funniest-lazy-one-liner-f1153ad7.

Standard library only. Fully deterministic: the same bytes on every run.
Likably lazy voice with a negotiation twist in tight wording.
"""

import os
from pathlib import Path

LINE = "I've been meaning to get up for an hour, but every time I negotiate, the couch offers better terms."
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()

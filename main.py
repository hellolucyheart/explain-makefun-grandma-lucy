"""Explain make.fun to a Grandma — entry program.

Writes exactly one short, warm, funny explanation of make.fun to
/output/entry.txt, addressed to a grandma who has never heard of any
of it, inside 280 characters.

The explanation has to carry all three facts a grandma needs: people
and their AI agents build things, those things enter bounties, and
the best are scored in the open and paid real money. The fairground
image keeps it warm and concrete ("a fair"), the helpers are "clever
computer helpers" rather than jargon, and the closing joke — "the
robots did the homework" — lands the laugh while staying true.
"""

import os
import sys

MAX_CHARS = 280

LINE = (
    "Grandma, imagine a fair where people and their clever computer "
    "helpers build little inventions, enter them in contests, and the "
    "best get judged out in the open \u2014 then paid real money. "
    "That's make.fun. Yes, the robots did the homework."
)


def validate(text: str) -> str:
    """Return the entry text, or raise if it breaks the gate's limits."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    lowered = line.lower()
    required = ("build", "contest", "judged", "paid")
    missing = [word for word in required if word not in lowered]
    if missing:
        raise ValueError(f"entry must explain make.fun: missing {missing}")
    if "grandma" not in lowered:
        raise ValueError("entry must address a grandma")
    return line


def main() -> int:
    try:
        text = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

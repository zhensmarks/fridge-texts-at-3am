"""Entry for make.fun "The Fridge Texts at 3AM".

The grader runs `python3 -P -s main.py` and reads one text out of
`/output/entry.txt`: the whole entry is the single sentence below,
the message the fridge sends its owner at three in the morning.
"""

import os

MESSAGE = (
    "It's 3 a.m. and we both know you're eating shredded cheese over the sink. "
    "I've kept your secret for two years. Close the door."
)


LIMIT = 160


def main() -> None:
    if not 1 <= len(MESSAGE) <= LIMIT:
        raise SystemExit(f"the gate takes 1 to {LIMIT} characters, this line has {len(MESSAGE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(MESSAGE)
    print(path, len(MESSAGE), "characters")


if __name__ == "__main__":
    main()

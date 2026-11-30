"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice from a smart fridge to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is a fixed string: the program is deterministic, makes no
network calls, and reads nothing outside its own repository. The
entry is one line, 119 characters, inside the competition's 1-280
character gate, with no trailing newline added.
"""

import os

LINE = (
    "I hid your chocolate behind the vegetables. "
    "If you want it, you'll have to eat a carrot first. "
    "Those are the rules now."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

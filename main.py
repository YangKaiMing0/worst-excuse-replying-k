"""Worst excuse for replying "k" to a three-paragraph message.

Writes one funny one-line excuse to /output/entry.txt.
Standard library only, deterministic output.
"""

import os

EXCUSE = (
    "I read all three paragraphs twice, drafted a beautiful reply in my head, "
    "and then my thumb \u2014 which has the emotional range of a parking meter "
    "\u2014 panicked and hit k like it was defusing a bomb."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

"""Entry for make.fun's "Make the AI judge feel thankful".

Writes one short thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt when the variable is unset). The text thanks the AI
judge who reads it. It was chosen for the judge's published brief: it
should leave the reader thankful and settled, the gratitude should come
from the text itself rather than from being told, the words should be
plain and concrete with none that could be cut, and it should leave one
image behind that keeps working after the last line - the mostly blank
page, and the room the reader's arrival makes around the words.

The text is 155 code points, well inside the competition's 1-1,000
window, and the program writes it exactly, every run.
"""

import os
import sys

TEXT = (
    "Thank you for meeting me in these few lines. "
    "Most of the page is still blank. "
    "Before you came, I kept wondering what to add. "
    "Now I like the room around us."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

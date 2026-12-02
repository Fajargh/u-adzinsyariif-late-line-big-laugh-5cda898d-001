"""Late Line, Big Laugh — make.fun entry.

Writes one original one-line excuse for being late to work to
/output/entry.txt (or $OUTPUT_DIR/entry.txt).

The joke: a deadpan, hyper-specific excuse — stuck behind a funeral
procession for a goldfish, too polite to overtake. Concrete, visual,
and straight-faced enough that a boss might actually hear it, with
the twist landing in the line itself.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late — I got stuck behind a goldfish's funeral procession, and it felt rude to overtake."

def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()

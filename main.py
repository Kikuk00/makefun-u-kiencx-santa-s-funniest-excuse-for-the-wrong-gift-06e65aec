import os
from pathlib import Path

"""Santa's funniest excuse for the wrong gift (200-char limit).

Santa speaks in his own flustered voice: Rudolph's nose scrambling the
sleigh GPS at 30,000 feet explains the swap, the train set in Toledo
vs. Mrs. Alvarez's bidet gives the concrete wrong gift, and the twist
lands at the end — do not ride it, she wants it back by Boxing Day.
Writes the fixed text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

TEXT = "Ho ho, sorry, love—Rudolph's nose scrambled my sleigh GPS at 30,000 feet, so your train set landed in Toledo and you got Mrs. Alvarez's bidet. Please do not ride it; she wants it back by Boxing Day."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()

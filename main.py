# Entry for The Printer Excuse Open — written from the brief, one line, one angle.

import os
from pathlib import Path

LINE = "My printer has perfect timing — it only stops working the exact moment I tell my boss the document is ready."


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()

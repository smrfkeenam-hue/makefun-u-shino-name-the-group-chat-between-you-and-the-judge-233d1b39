import os
from pathlib import Path

ENTRY = "objection: you're also the jury"


def main() -> None:
    """Write the one-line group chat name, with no trailing newline."""
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

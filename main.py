import os
from pathlib import Path

ENTRY = (
    "Maya, morning 412: I still check this mirror before the kettle, "
    "and your note still beats coffee. Lunch packed. Tomorrow, your turn."
)


def output_path() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    if raw.endswith(".txt"):
        return path
    return path / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

import os
from pathlib import Path

BEATS = (
    "I asked my assistant to remind me to call Mom; ",
    "at 6:15 it called her itself and said, ",
    "'He's been meaning to. Since March.'",
)


def entry_line() -> str:
    line = "".join(BEATS)
    if not 1 <= len(line) <= 140 or not line.strip() or "\n" in line:
        raise ValueError("entry must be one non-blank line of 1-140 characters")
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry_line(), encoding="utf-8")


if __name__ == "__main__":
    main()

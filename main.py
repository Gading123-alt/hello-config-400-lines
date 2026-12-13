import os
from pathlib import Path

ENTRY = "Hello needed one line; the other 399 are a restraining order keeping it from paging Priya at 3 a.m. again."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

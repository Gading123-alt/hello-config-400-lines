import os
from pathlib import Path

ENTRY = (
    "The other 399 lines are my alibi: without greeting.locale=en-US, "
    "audit.enabled=true and Priya's waiver, Hello World greets production "
    "in 14 languages at once."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

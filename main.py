import os

ENTRY = (
    "I deleted the working print() and added 400 lines of config so, when "
    "'Hello World' pages Priya at 3 a.m. again, the logs blame YAML, not me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

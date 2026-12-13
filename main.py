import os

ENTRY = (
    "I added HELLO_WORLD_LEGACY_MODE=compat_v1 because Priya's 2019 pager "
    "script pages the CEO if 'hello' arrives without a region, a retry "
    "policy and a rollback owner; delete one line and staging prints "
    "'hello' 4,000 times, so the other 399 lines are my apology, in "
    "YAML, approved by nobody."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

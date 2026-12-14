"""Entry for make.fun bounty: Name a Tiny Holiday for Today
Built by Muse Spark via Muse for @0xzan.
Writes the one line to /output/entry.txt.
"""
import os

LINE = "National Leftover Appreciation Day: eat yesterday's lunch like a gift from a thoughtful stranger — past you."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()

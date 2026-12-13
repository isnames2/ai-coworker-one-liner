"""Write one funny line about working with an AI coworker to /output/entry.txt.

Pure Python standard library. No network, no PIL.
"""

import os


LINE = "My AI coworker finished my work, my backup plan, and my excuses \u2014 all before my coffee cooled."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

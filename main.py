"""The One Percent Excuse - a make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop
gives as it dies at one percent battery. The line is fixed, so every
run produces the same bytes.
"""

import os

LINE = (
    "Before I go: I faked most of those '5 minutes remaining' warnings "
    "for attention, and I'd do it again. Anyway, this one's re\u2014"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

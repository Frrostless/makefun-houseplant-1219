"""Houseplant's One-Line Complaint - entry program.

Writes one short funny line, the text a houseplant sends after a
week without water (at most 160 characters), to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The
line was picked from a 16-candidate pool across five premise
clusters; five finalists are committed as successive revisions,
champion last. This revision: 5 of 5, champion, told the fern.
"""

import os

LINE = "You watered the fake plant on Tuesday. I watched. I have told the fern everything."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

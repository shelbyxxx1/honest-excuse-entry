"""The Honest Excuse entry.

Writes one slightly-too-honest excuse for a missed deadline to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, else /output).
"""

import os

LINE = (
    "Sorry — I spent 40 minutes renaming the file so the version "
    "history would look like I'd started Tuesday, then believed "
    "my own cover story."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

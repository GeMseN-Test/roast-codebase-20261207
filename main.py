"""One Line, No Mercy: Roast Your Codebase — entry writer.

Writes the single roast line (125 chars, one sentence, gate max 180)
to entry.txt inside the output directory.
"""

import os

ENTRY = (
    "Our feed loads 85,000 rows into memory to show ten, OOM-killing "
    "six pods an hour to reimplement LIMIT 10 at enterprise scale."
)


def main() -> None:
    # Gate: 1-180 chars of UTF-8 text; ENTRY is 125 chars, one sentence.
    assert 1 <= len(ENTRY) <= 180
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

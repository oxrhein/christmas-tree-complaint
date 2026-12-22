"""One line spoken by the Christmas tree itself on Christmas morning.

The tree survived the saw and the roof rack, held 214 lights all night,
and now, at 6 a.m. on Christmas morning, its one complaint is about the
cat, the stolen glass pickle, and the dog who is about to take the blame.
"""

import os


LINE = (
    "I survived the saw, the roof rack, and 214 lights for this 6 a.m. "
    "shift: your cat stole the glass pickle and framed the dog."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

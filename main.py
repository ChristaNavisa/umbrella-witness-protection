"""Witness Protection: the umbrella's excuse for vanishing in the rain."""

import os

LINE = (
    "I'm in witness protection: at 6:10 Rosa ditched me inside-out "
    "in the gutter and ran off with a poncho, and she knows I saw."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

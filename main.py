#!/usr/bin/env python3
"""Write Grandpa's funniest one-liner to /output/entry.txt."""

import os

LINE = (
    "I changed the Wi-Fi password to askyourgrandma so you'd have to "
    "visit her first. She changed it to askyourgrandpa. We are now in "
    "a hostage negotiation. -Grandpa"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()

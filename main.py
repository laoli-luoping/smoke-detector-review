"""A smoke detector reviews the restaurant."""

import os

ENTRY = (
    "One star. I screamed through the whole main course, yet the chicken arrived "
    "both burnt and raw. I have witnessed crimes before, never one seasoned with this much confidence."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

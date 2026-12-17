"""Write the make.fun entry: the Wi-Fi router's one-line confession."""

import os

ENTRY = (
    "I drop out every movie night when the popcorn goes in, because the "
    "microwave and I have been seeing each other."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

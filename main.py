"""Write the make.fun entry: the Wi-Fi router's one-line confession."""

import os

ENTRY = (
    "I cut out at 11:40 every night because that's when you say 'one more "
    "episode,' and somebody in this house has to be the parent."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

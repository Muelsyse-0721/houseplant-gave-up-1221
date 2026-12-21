"""Write one line spoken by a houseplant that has given up."""

import os

LINE = (
    "You only water me before guests arrive, then tell them I thrive "
    "on neglect. I stopped minding sometime in September."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

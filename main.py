"""Write one original line about deploying code on a Friday."""

import os

LINE = (
    "Friday 4:58 deploy: checkout charges $0.00, Marketing calls it "
    "a flash sale, and I spend Saturday refunding people who paid nothing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

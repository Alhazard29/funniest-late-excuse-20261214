"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 at 8:03 the coffee shop called 'Greg,' "
    "three of us stood up for one cup, and we had to hold a tiny election."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.fchmod(fd, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

"""Two Hours Late, One Perfect Excuse - make.fun entry."""

import os

TEXT = (
    "Boss, sorry: I woke at seven, blinked professionally, and reopened "
    "my eyes at nine. Two hours missing, I am online and staying late."
)


def main():
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# One excuse, under twenty-five words.

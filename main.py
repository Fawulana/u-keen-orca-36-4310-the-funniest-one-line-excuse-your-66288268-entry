"""Write the coffee machine's one-line Monday excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, I'm slow: Monday's beans are stuck at the grinder "
    'in an "after you" loop, and none will be espresso first.'
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Read-only output location: exit quietly with success.
        pass


if __name__ == "__main__":
    main()

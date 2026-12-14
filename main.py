"""Write one short, honest excuse for missing a deadline."""

import os

EXCUSE = (
    "Honestly, I missed the deadline because I kept handing the work to "
    "tomorrow-me, convinced he was a far more disciplined employee — "
    "and he kept handing it back."
)


def main() -> None:
    # The grader reads /output/entry.txt; fall back to a local file only
    # when /output cannot be created (e.g. a plain local run).
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()

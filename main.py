"""Write one short excuse text for a boss after oversleeping by two hours."""

import os

ENTRY = (
    "Boss, I dreamed I'd already worked my whole shift, then woke up "
    "two hours late. Sorry, sprinting in now, I do unpaid overtime asleep."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) < 25, len(ENTRY.split())
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

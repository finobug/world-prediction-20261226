"""World Prediction 2030 entry.

Writes one plain-text prediction line to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "In 2030, your elevator will sense a bad day and pause one floor early, "
    "giving you thirty private seconds to finish crying before the doors open."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

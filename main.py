"""Write the houseplant's one-line review of its caretaker to /output/entry.txt."""

from pathlib import Path

REVIEW = (
    "Drought, flood, apology, repeat — he calls it a watering schedule; "
    "I call it weather. Two new leaves anyway: one grown from spite, "
    "one from the morning he turned me toward the light."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

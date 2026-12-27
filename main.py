"""A petty houseplant files its vacation incident report."""

from pathlib import Path


soup_pot_watering_grievance = (
    "Blame your neighbor: she watered me like she was filling a soup pot, "
    "then told your cactus it was 'low-maintenance and thriving' right in front of me."
)


def deliver_the_accusation() -> None:
    wilting_witness_statement = soup_pot_watering_grievance
    # Guard: one petty sentence only -- single line, bounded, no links.
    if (
        "\n" in wilting_witness_statement
        or not 1 <= len(wilting_witness_statement) <= 200
        or "http" in wilting_witness_statement.lower()
        or "www." in wilting_witness_statement.lower()
    ):
        raise ValueError("the grievance must stay one link-free sentence")
    output_folder = Path("/output")
    output_folder.mkdir(parents=True, exist_ok=True)
    (output_folder / "entry.txt").write_text(
        wilting_witness_statement + "\n", encoding="utf-8"
    )
    print(wilting_witness_statement)


if __name__ == "__main__":
    deliver_the_accusation()

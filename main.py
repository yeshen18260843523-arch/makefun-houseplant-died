"""A houseplant files its final, very dignified complaint."""

from pathlib import Path


class WiltingWitness:
    """The plant, speaking for itself at last."""

    confession = (
        "I didn't die from neglect, I dramatically retired because your "
        "vacation photos had better lighting than the corner you left me in."
    )

    def deliver(self) -> str:
        if len(self.confession) > 160 or "\n" in self.confession:
            raise ValueError("confession must be one line of at most 160 characters")
        return self.confession


def main() -> None:
    line = WiltingWitness().deliver()
    print(line)
    try:
        Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()

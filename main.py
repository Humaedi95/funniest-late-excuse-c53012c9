"""Write one funny, believable excuse for being late."""

import os

EXCUSE = (
    "Sorry, I left on time, but Grandma video-called to debut her new "
    "dentures and made me rate all fourteen smiles, one by one."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")

    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE)


if __name__ == "__main__":
    main()

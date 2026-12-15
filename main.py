"""Write one excuse for a missed 9 AM call to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, I joined the 9 AM call on time — yesterday's invite — "
    "and nodded at nobody for ten minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

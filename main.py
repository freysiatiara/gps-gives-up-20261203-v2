"""Where the GPS Finally Gives Up — v2 entry.

Writes the one-liner to /output/entry.txt (the competition's entry file).
Python standard library only; no network, no arguments, no side effects
beyond the single output file.
"""

LINE = "I've rerouted you to the nearest paper map. It's in a museum. Good luck."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads this file as a different user; make it world-readable.
    import os

    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    write_entry()

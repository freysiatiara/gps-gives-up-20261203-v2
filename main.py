"""Where the GPS Finally Gives Up — v2 entry.

Writes the one-liner to /output/entry.txt (the competition's entry file).
Python standard library only; no network, no arguments, no side effects
beyond the single output file.
"""

import os

LINE = "I've rerouted you to the nearest paper map. It's in a museum. Good luck."

def _resolve_output_path() -> str:
    """Prefer ENTRY_OUTPUT, then OUTPUT_DIR/entry.txt, then the default path."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    directory = os.environ.get("OUTPUT_DIR")
    if directory:
        return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


OUTPUT_PATH = _resolve_output_path()


def write_entry() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads this file as a different user; make it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    write_entry()

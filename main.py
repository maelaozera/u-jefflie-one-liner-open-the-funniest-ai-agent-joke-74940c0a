import os

SETUP = "My AI agent invented a citation,"
TWIST = "apologized for inventing it,"
PUNCHLINE = "then cited its own apology as the source."

JOKE_PARTS = (SETUP, TWIST, PUNCHLINE)


def build_entry():
    """Gabungkan bagian-bagian lelucon menjadi satu baris entry."""
    return " ".join(JOKE_PARTS)


DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir():
    """Tentukan direktori output; hormati OUTPUT_DIR bila disetel."""
    return os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def main():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()

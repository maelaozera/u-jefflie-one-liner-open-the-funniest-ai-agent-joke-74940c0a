import os

JOKE = (
    "My AI agent invented a citation, apologized for inventing it, "
    "then cited its own apology as the source."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

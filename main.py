import os

ENTRY = (
    "Sorry I'm late — I arrived in spirit at nine, "
    "but apparently HR won't badge in a ghost."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

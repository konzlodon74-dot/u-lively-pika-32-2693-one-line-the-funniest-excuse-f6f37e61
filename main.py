import os

LINE = (
    "Sorry I'm late: my toddler hid my keys in the toilet, flushed twice "
    "for luck, and charged me three fruit snacks to reveal the backup pair."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

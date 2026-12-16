import os

LINE = (
    "I didn't jam five minutes before your deadline — I was just holding "
    "your report hostage until someone finally refilled my paper tray "
    "like I asked three weeks ago."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

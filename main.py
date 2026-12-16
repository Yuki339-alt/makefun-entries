import os

HOLIDAY = (
    "National Second-Sock Day: wear mismatched socks and thank "
    "the laundry for choosing your outfit."
)


def celebrate() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY + "\n")


if __name__ == "__main__":
    celebrate()

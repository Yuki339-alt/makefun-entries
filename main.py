import os

EXCUSE = (
    "Sorry I'm late — my alarm went off, I negotiated, "
    "and it won the first round."
)


def apologize() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    apologize()

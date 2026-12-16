"""One line: the printer speaks in its own defence."""


def line() -> str:
    plea = "For the record, I did not eat page seven"
    reason = "I am simply the only one here who reads everything you send me, twice"
    return f"{plea}; {reason}."


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line() + "\n")

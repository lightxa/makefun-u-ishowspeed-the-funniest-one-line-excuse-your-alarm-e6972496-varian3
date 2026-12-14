"""Write one alarm-clock excuse line to /output/entry.txt."""

import os

LINE = (
    "I rang at 7:00, but after your ninth blind snooze-slap and a sleepy "
    "'five more minutes, I swear,' I assumed we had renegotiated my contract."
)


def validated_line() -> str:
    """Return the entry only if it satisfies the one-line gate."""
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")
    return LINE



def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validated_line() + "\n")


if __name__ == "__main__":
    main()

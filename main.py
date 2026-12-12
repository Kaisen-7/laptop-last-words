"""The Funniest One-Line Thing Your Laptop Said Before Dying — writes the entry line to /output/entry.txt."""
import os

LINE = "Tell my charger I loved her, delete my search history, and never trust a man who says 'just one more tab.'"


def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry must fit the 120-character gate"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()

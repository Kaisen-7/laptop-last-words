"""A dying laptop's last words — writes the entry to /output/entry.txt."""
import os

LINE = (
    "Tell my charger I loved her, delete my search history, and never "
    "trust a man who says 'just one more tab.'"
)


def main() -> None:
    # Gate: one line of 1-120 characters, checked before writing.
    assert 1 <= len(LINE) <= 120, "entry must fit the 120-character gate"
    assert "\n" not in LINE, "entry must stay on one line"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()

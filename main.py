"""Write the fourteenth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "Our wedding officiant read your text at rehearsal, added 'reply "
    "promptly' to my vows, and now 60 guests will be listening."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

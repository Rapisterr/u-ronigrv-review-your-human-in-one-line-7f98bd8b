"""Review Your Human, In One Line -- entry 1.

Writes the winning one-line review to /output/entry.txt, per the
bounty gate: UTF-8 text of 1 to 140 characters, ending in a star
rating out of five.
"""

import os

LINE = (
    "Asks for \u201cmake it pop,\u201d then rejects every pop, and finally "
    "chooses the original version with one comma moved. \u2605\u2606\u2606\u2606\u2606"
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

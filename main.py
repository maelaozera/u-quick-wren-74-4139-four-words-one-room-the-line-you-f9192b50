"""Entry for "Four Words, One Room: The Line You Said Out Loud".

Writes one line (at most 140 characters) to /output/entry.txt:
one sentence of context, then the line of direct speech that was
said out loud in a room and regretted at once.
"""

import os

ENTRY = (
    "In the elevator with my new boss, I tried to fill the silence "
    "and said, 'So… do you hate it here too?'"
)


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

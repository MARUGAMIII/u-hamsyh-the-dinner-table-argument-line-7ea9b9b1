#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion to
/output/entry.txt (UTF-8, 1-180 characters). Python standard library only.

The line: seconds are not greed but the only honest review a cook ever
gets -- an attack on the table rule that seconds mean gluttony, with a
turn that flatters the cook while accusing the polite side of the table
of lying. Everyone at the table has a stake: who takes seconds, and
whose cooking is being judged. The line opens on the word itself,
"Seconds", so the punch lands before the sentence has finished its
first breath.
"""

import os

ENTRY = "Seconds aren't greed; they're the only honest review a cook ever gets."

# Validation gate: the entry must stay one ASCII line of 1-180 chars.
# The entry text itself is never changed by this gate.
def validate_entry(text):
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")
    if not text.isascii():
        raise ValueError("entry must be ASCII only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text

OUTPUT_PATH = "/output/entry.txt"


def write_entry(text, path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    validate_entry(ENTRY)
    write_entry(ENTRY)

if __name__ == "__main__":
    main()

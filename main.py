"""The funniest doomsday prediction.

Writes one line, at most 200 characters, to /output/entry.txt:
the day the world ends, with a short funny reason. The joke is the
collision of cosmic scale with the most boring Tuesday errands —
no meteor, no warning, just a calendar clash.
"""
import os

ENTRY_TEXT = "The world ends on a Tuesday, because the universe scheduled the apocalypse between my dentist appointment and laundry day."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

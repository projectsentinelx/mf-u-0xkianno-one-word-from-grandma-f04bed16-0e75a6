import os

# The one word grandma texts about AI.
WORD = "Contraption"


def write_entry(text):
    """Write the word to /output/entry.txt (1..30 chars, no trailing newline)."""
    data = text.encode("utf-8")
    assert 1 <= len(text) <= 30 and text.strip(), "entry must be 1..30 non-blank chars"
    for d in ("/output", "output"):
        try:
            os.makedirs(d, exist_ok=True)
            path = os.path.join(d, "entry.txt")
            with open(path, "wb") as f:
                f.write(data)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    print(write_entry(WORD))

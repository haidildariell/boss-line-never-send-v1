"""One Line to Your Boss You'd Never Send — make.fun entry."""

_OPENING = "You said remote work 'kills culture' on Zoom from your Tahoe lake house, "
_CLOSING = "so I now commute 90 minutes to wave at your empty chair in person."
ENTRY_TEXT = _OPENING + _CLOSING

MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(text):
    """Entry must be a single line within the competition length limits."""
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    return text


def write_entry():
    import os

    validate_entry(ENTRY_TEXT)

    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(ENTRY_TEXT + "\n")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to any output location")


def main():
    path = write_entry()
    print(f"wrote {len(ENTRY_TEXT)} chars to {path}")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()

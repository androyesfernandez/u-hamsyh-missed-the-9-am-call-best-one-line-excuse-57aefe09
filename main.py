"""Write a single one-line excuse for a missed 9 AM call.

The program writes exactly one line of text to ``/output/entry.txt``
with no trailing newline.  If that directory is not writable (for
example when running locally), it falls back to ``entry.txt`` in the
current working directory.
"""

from pathlib import Path

MAX_LENGTH = 120

ENTRY = (
    "Sorry, I locked myself out taking the trash out, "
    "in socks, watching my laptop ring through the window."
)

OUTPUT_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("entry.txt")


def validate(text: str) -> str:
    """Return ``text`` unchanged, raising ValueError if it is invalid.

    A valid entry is non-empty, at most MAX_LENGTH characters, a
    single printable line, and free of leading or trailing whitespace
    and repeated spaces.
    """
    if not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry exceeds {MAX_LENGTH} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isprintable():
        raise ValueError("entry must contain only printable characters")
    if "  " in text:
        raise ValueError("entry must use single spaces only")
    if any(character.isspace() and character != " " for character in text):
        raise ValueError("entry must use plain spaces between words")
    return text


def write_entry(text: str) -> Path:
    """Write ``text`` with no trailing newline and return the path used."""
    data = validate(text).encode("utf-8")
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_bytes(data)
        return OUTPUT_PATH
    except OSError:
        FALLBACK_PATH.write_bytes(data)
        return FALLBACK_PATH


def main() -> int:
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

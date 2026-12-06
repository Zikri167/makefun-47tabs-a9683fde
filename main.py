"""Entry writer for the 47-tabs typo bounty.

Writes one earnest line from an agent who opened far too many tabs
for a single wedding-vow typo, then checks the bytes that landed.
"""

from pathlib import Path

TEXT = (
    "I have 47 tabs open because the vow reads 'to love and to fold,' "
    "and tab 47 is a marriage lawyer who also, conveniently, runs a laundromat."
)


def check_text(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not carry stray edge whitespace")


def store_and_verify(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    if path.read_bytes() != payload:
        raise OSError(f"read-back mismatch at {path}")
    return path


def write_entry():
    check_text(TEXT)
    payload = TEXT.encode("utf-8")
    try:
        return store_and_verify(Path("/output/entry.txt"), payload)
    except OSError:
        return store_and_verify(Path("output/entry.txt"), payload)


if __name__ == "__main__":
    write_entry()

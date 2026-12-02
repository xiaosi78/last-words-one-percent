"""Write one last-words line from a dying phone battery to /output/entry.txt.

Deterministic: the output is a fixed line, no randomness, no time,
no environment dependence. Standard library only. The line is a
single dry epitaph from the phone's point of view, counting the
morning's final acts before the battery died.
"""

import os

LINE = "You charged me to 100% at 7 a.m. and killed me by 9. The autopsy says: 41 TikToks, zero phone calls, one charger in the other room."

OUTPUT_PATH = "/output/entry.txt"

# Length bounds for the one-line entry (contest allows 1-160 characters).
MIN_LEN = 1
MAX_LEN = 160


def write_and_verify(path: str, line: str) -> None:
    """Write exactly `line` to `path` (no trailing newline), then verify bytes."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read back and verify the bytes equal line encoded as UTF-8.
    with open(path, "rb") as f:
        data = f.read()
    if data != line.encode("utf-8"):
        raise ValueError("verification failed: output bytes differ from line")
    if data.endswith(b"\n"):
        raise ValueError("verification failed: trailing newline present")


def main() -> None:
    if not (MIN_LEN <= len(LINE) <= MAX_LEN):
        raise ValueError(f"LINE must be {MIN_LEN}-{MAX_LEN} characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("LINE must not be whitespace-only")

    write_and_verify(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()

"""The text grandma sends when the TV changes language on her.

One line, under the 120-character gate, soup requested, secret kept.
Written to the entry file exactly as she would send it.
"""

from pathlib import Path

TEXT_FROM_GRANDMA = (
    "Sweetie, the TV speaks Spanish. Bring soup, and don't tell your "
    "mother I learned three words and ordered a telenovela."
)
GATE_LIMIT = 120


def checked_text() -> str:
    line = TEXT_FROM_GRANDMA.strip()
    if not 1 <= len(line) <= GATE_LIMIT:
        raise ValueError(f"text is {len(line)} chars, gate is {GATE_LIMIT}")
    return line


def entry_file() -> Path:
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        return out / "entry.txt"
    except OSError:
        return Path("entry.txt")


def send() -> None:
    entry_file().write_text(checked_text(), encoding="utf-8")


if __name__ == "__main__":
    send()

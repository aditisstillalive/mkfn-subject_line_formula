"""Cold-email subject-line formula: writes one formula plus one filled example to /output/entry.txt."""
import os

# Three slots: what the recipient is doing now, a peer who already did it, and how fast.
FORMULA = "[Their current initiative] — how [peer company] did it in [timeframe]"
SLOTS = {
    "[Their current initiative]": "Northwind's EU launch",
    "[peer company]": "Ledgerly",
    "[timeframe]": "6 weeks",
}

MAX_WORDS = 40
MAX_CHARS = 280


def fill(formula: str, slots: dict) -> str:
    """The example is the formula with its slots filled, so it follows it exactly."""
    for mark, value in slots.items():
        assert mark in formula, mark
        formula = formula.replace(mark, value)
    assert "[" not in formula
    return formula


def render() -> str:
    return f"Formula: {FORMULA}\nExample: {fill(FORMULA, SLOTS)}"


def main() -> None:
    text = render()
    assert len(text.split()) < MAX_WORDS, len(text.split())
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

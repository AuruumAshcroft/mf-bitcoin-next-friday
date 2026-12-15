"""Bitcoin Next Friday entry: one exact number, one concrete reason.

Live context at build time (15 Dec 2026): BTC near $45,242 after a
4.5% daily drop and $463M of mostly-long liquidations. Friday
18 Dec carries a $2.47B options expiry with $51,000 max pain.
"""

import os

# Draft call, revised after the candidate tournament.
ENTRY = (
    "BTC $47,640 on Fri Dec 18: $2.47B options expire at $51,000 max pain "
    "— dealer pinning lifts BTC from $45,242, but weak spot demand caps it short."
)


def validate(text: str) -> str:
    """Fail fast unless the entry fits the sealed gate (1-160 chars)."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} chars, gate allows 160")
    if "$" not in text:
        raise ValueError("entry must name an exact USD price")
    return text


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(f"wrote {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()

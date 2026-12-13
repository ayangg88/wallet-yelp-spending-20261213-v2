"""A wallet reviews its owner like a disappointed restaurant customer.

The comedy comes from the receipts: two monthly subscriptions keep
charging for entertainment that goes unwatched and lessons that go
unspoken, yet the owner still blames the wallet for the spending.
The final line flips the accusation, because the wallet never chose
any of this; it is quite literally the money being spent.
"""

from pathlib import Path

ENTRY = "★☆☆☆☆ He pays $15.99 to stream shows he sleeps through, $12.99 to learn languages he won't speak, and calls me \"bad with money.\" Sir, I am the money."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

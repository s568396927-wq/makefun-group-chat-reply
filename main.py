"""One-line entry: 'The One Reply That Ends Any Group-Chat Argument'.

Writes the reply to /output/entry.txt for the program/v1 harness.
Strategy: declare both sides right, then change the subject to pizza —
nobody keeps arguing once food is on the table.
"""
import os

TEXT = "You are both right, which is exactly why we are ordering pizza instead."


def main() -> None:
    assert 1 <= len(TEXT) <= 180 and len(TEXT.split()) <= 25
    assert "\n" not in TEXT  # one reply, one line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(" ".join(TEXT.split()))


if __name__ == "__main__":
    main()

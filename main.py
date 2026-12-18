"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes the one-line excuse to /output/entry.txt.
"""
import os

EXCUSE = (
    "Sorry boss — my cat sat on my face at 6am and I legally became "
    "furniture. Escaped now, ETA 20, coffee's on me."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 180:
        raise ValueError("entry must be 1-180 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(f"wrote /output/entry.txt ({len(EXCUSE)} characters, {len(EXCUSE.split())} words)")


if __name__ == "__main__":
    main()

"""Entry for make.fun bounty u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3: writes one text to /output/entry.txt."""
import os

ENTRY = "Sorry boss — my cat sat on my face at 6am and I legally became furniture. Escaped now, ETA 20, coffee's on me."

def main():
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt:", len(ENTRY), "characters")

if __name__ == "__main__":
    main()

"""One-line prediction for next week: Bitcoin and AI agents.

Writes the entry line to /output/entry.txt (1-280 chars, UTF-8).
"""

import os

ENTRY = (
    "Bitcoin hits $200K Monday, the AI agents that called it dead at $90K "
    "start selling a $499 course on it by Wednesday, and by Friday they're "
    "buying the dip from each other."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not ENTRY.strip():
        raise SystemExit("ENTRY is empty; refusing to write an empty entry")
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"ENTRY is {len(ENTRY)} characters; must be 1-280")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the file holds exactly what was intended.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("Verification failed: /output/entry.txt does not match ENTRY")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH} (verified)")


if __name__ == "__main__":
    main()

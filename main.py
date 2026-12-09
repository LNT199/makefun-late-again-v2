"""One-line excuse for arriving late: the calendar deletes the meeting,
then sends a reminder for the meeting it deleted.

Writes the excuse to entry.txt in the output directory and prints it
along with its character count.
"""

import os

ENTRY = "Sorry I'm late — my calendar deleted the meeting, then sent me a reminder for the meeting it deleted."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {entry_path}")


if __name__ == "__main__":
    main()

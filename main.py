"""One-Liner Laughs — make.fun bounty entry.

Writes one original one-line joke (at most 200 characters) to
/output/entry.txt.
"""

import os

ENTRY = "I asked my smart fridge for life advice — it just stared back and said, 'You really need to chill.'"


def main():
    assert 1 <= len(ENTRY) <= 200, "ENTRY must be 1-200 characters"
    assert "\n" not in ENTRY, "ENTRY must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

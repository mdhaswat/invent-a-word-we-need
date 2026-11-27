"""Invent a Word We Need: dotghost.

Writes one invented English word and its one-line definition to
/output/entry.txt. Pure standard library, deterministic.
"""

import os

ENTRY = "dotghost \u2014 the reply that never arrives after the typing dots appear, then vanish."

# The gate allows 1-140 characters; refuse to write an entry that cannot pass it.
if not 1 <= len(ENTRY) <= 140:
    raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

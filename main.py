"""Write the v2 one-word Wi-Fi entry (46 chars) to /output/entry.txt.

Format per RULES.txt: one word for Wi-Fi speed, then a note of at most
eight words; this note is five. See CANDIDATES.md for the gate vs v1.
"""

import os

ENTRY = "Chaperoned. No kiss loads without supervision."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

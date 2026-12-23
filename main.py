"""Write the one-line entry for u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c to /output/entry.txt."""
import os

ENTRY = 'Glacial. Streaming pauses to let glaciers overtake.'


def main() -> None:
    # Finisher second pass: gate is one clean line, written atomically so a
    # reader never sees a partial entry.
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 180, "gate: entry must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()

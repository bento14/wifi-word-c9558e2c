"""Write the one-line entry for u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c to /output/entry.txt."""
import os

ENTRY = 'Glacial. Streaming pauses to let glaciers overtake.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Standup Alibi Sprint — writes the one-sentence entry to /output/entry.txt."""

import os

ENTRY = "My neighbor's rooster learned to mimic my 9 a.m. standup alarm, so I spent the meeting debugging which of us was the cron job."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

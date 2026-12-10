#!/usr/bin/env python3
"""Submission: one-line excuse for being late."""

import os

ENTRY = "I was on time until my smartwatch called my heart rate 'concerning' and booked me a lie-down instead."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

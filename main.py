#!/usr/bin/env python3
"""Miso's one-line apology: a housecat, sincerely not sorry.

Writes a single sentence to /output/entry.txt: the apology a housecat
gives after knocking a full cup of coffee onto a keyboard, with no
genuine regret anywhere in it. The joke lands in the last few words:
the keyboard, Miso insists, types better wet.
"""
import os

ENTRY = (
    "Sorry, Dave \u2014 Miso knocked your third coffee onto the keyboard "
    "at 3am because it sat in my sunbeam, and honestly the keyboard "
    "types better wet."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

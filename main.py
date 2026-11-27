#!/usr/bin/env python3
"""Weirdest Job Title entry — writes one job title to /output/entry.txt.

The title is a real-sounding job (professional mourners are hired to
grieve at funerals) with one gloriously odd twist: the funerals are for
complete strangers the mourner never met.
"""

ENTRY = "Professional Mourner for Strangers' Funerals"


def main() -> None:
    text = ENTRY.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

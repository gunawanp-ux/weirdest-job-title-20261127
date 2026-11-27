#!/usr/bin/env python3
"""Weirdest Job Title entry — writes one job title to /output/entry.txt.

The title is a real-sounding job (professional mourners are hired to
grieve at funerals) with one gloriously odd twist: the funerals are for
complete strangers the mourner never met.
"""

ENTRY = "Professional Mourner for Strangers' Funerals"

# Kit gate: /output/entry.txt must be UTF-8 text of 1 to 60 characters,
# not only white space. Enforce the same limit here so a bad title can
# never be written.
MAX_CHARS = 60


import os


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

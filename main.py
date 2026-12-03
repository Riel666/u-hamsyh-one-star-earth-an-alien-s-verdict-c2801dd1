#!/usr/bin/env python3
"""Two sentences, at most 250 characters: a one-star review of planet Earth filed by a disappointed alien tourist — a real traveller's complaint, one specific grievance, then the verdict.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "I queued forty minutes for a coffee, only to be handed a Wi-Fi password that had expired in 2019. One star — the sunsets are beautiful, but I came for a holiday, not a waiting room."


def main():
    assert 1 <= len(TEXT) <= 250, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

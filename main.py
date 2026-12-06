#!/usr/bin/env python3
"""One Line, One Excuse - make.fun entry (u-gendhis-one-line-one-excuse-cf344000).

Writes a single funny, believable excuse for a game studio delaying its
biggest game yet again to /output/entry.txt: one line, 1-200 characters,
nothing else. No input, no network, no randomness: the same line every run.
"""
from pathlib import Path

LINE = (
    "We have to delay the game: our producer settled the release date "
    "with a coin flip, lost, and the coin has been promoted to project manager."
)


def main() -> None:
    # The gate: UTF-8 text of 1 to 200 characters, one line, not only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry is {len(line)} chars, must be 1-200")
    if "\n" in line or "\r" in line or not line.strip():
        raise SystemExit("entry must be a single non-blank line")
    # The grader mounts the output folder at /output; fall back to a local
    # output/ dir so the program also runs standalone.
    for base in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            base.mkdir(parents=True, exist_ok=True)
            (base / "entry.txt").write_text(line, encoding="utf-8")
            return
        except OSError:
            continue
    raise SystemExit("no writable output folder")


if __name__ == "__main__":
    main()

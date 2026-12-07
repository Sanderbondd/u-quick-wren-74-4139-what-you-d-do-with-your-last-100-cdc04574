#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry program.

Writes a single line (at most 280 characters) to /output/entry.txt saying
exactly what the entrant would spend their last $100 on and why.

Deterministic, no network, no secrets, standard library only.
"""

import os

ENTRY = (
    "My last $100 buys a $38 train ticket home, $47 of groceries to fill "
    "my mum's fridge, and $15 of flowers for the neighbour who fed me when "
    "I was broke \u2014 because the last money should repay the first "
    "kindness."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry text is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)

    # Post-write read-back verification: confirm what landed on disk is
    # exactly the validated line, byte for byte, before reporting success.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("read-back mismatch: file contents differ from entry text")
    if not (1 <= len(written) <= MAX_CHARS):
        raise SystemExit("read-back failed gate: %d characters" % len(written))
    if written != written.strip() or "\n" in written:
        raise SystemExit("read-back failed: entry is not one clean line")

    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))
    print("read-back verified: %d characters, single line, gate passed" % len(written))


if __name__ == "__main__":
    main()

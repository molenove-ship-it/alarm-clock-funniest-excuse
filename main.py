#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse - make.fun entry (program/v1).

Writes one line, the excuse an alarm clock gives for failing to wake
its owner, to /output/entry.txt. Deterministic: no input, no network,
no randomness.
"""
import os

ENTRY = "I rang. You negotiated with the snooze button."

# The bounty gate: /output/entry.txt must hold one line of 1-100
# characters, spoken by the clock, not only white space. Fail loudly
# here instead of submitting a line the judge would never see.
if not (1 <= len(ENTRY) <= 100):
    raise ValueError(f"entry must be 1-100 characters, got {len(ENTRY)}")
if "\n" in ENTRY or ENTRY != ENTRY.strip():
    raise ValueError("entry must be a single line with no surrounding whitespace")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Deterministic entry for make.fun: Your Phone at 3%.

The phone gets one dying sentence, so it spends it on the most
specific betrayal available: a fully capable 20,000mAh power bank
sitting in the other bag by the door, never fetched. No charger
begging, no brightness gag -- just a faithful device dying within
reach of rescue that its owner packed in the wrong bag.
"""

import os

ENTRY = (
    "At 3%, tell the 20,000mAh power bank in your other bag "
    "by the door I died waiting like a fool."
)


def check(line):
    """Hold the line to the kit gate: one line, 1-140 characters."""
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert "  " not in line, "no double spaces"
    assert line.endswith("."), "one complete sentence"


def main():
    check(ENTRY)
    data = ENTRY.encode("utf-8")
    # The harness reads /output/entry.txt; fall back to a local
    # output/ folder when /output is not writable (local runs).
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "wb") as fh:
            fh.write(data)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "wb") as fh:
            fh.write(data)
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()

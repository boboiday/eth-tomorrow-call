#!/usr/bin/env python3
"""Write the ETH tomorrow price call to /output/entry.txt."""

import os

ENTRY = (
    "ETH falls to $1,355 tomorrow as the Fed's 25bp rate hike at 19:00 UTC "
    "today drains dollar liquidity. A trade at $1,512 proves this call wrong."
)


def main() -> None:
    # The $1,355 downside call must stay inside the 240-char gate.
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError("ETH call length broke the gate; refusing to write entry.txt")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

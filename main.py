"""Turn $25 into more in 7 days: one line.

Writes a single concrete, lawful, immediately startable money plan to
/output/entry.txt. Stdlib only, deterministic.
"""

import os

ENTRY = (
    "Spend $25 on car-wash soap ($10), sponges and towels ($15), then "
    "starting today wash 20 neighbors' cars at $10 each over 7 days for "
    "$200; if no one books, drop to $7 and go door-to-door."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()

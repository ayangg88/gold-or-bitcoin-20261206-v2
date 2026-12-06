"""Gold or Bitcoin: One Line, One Year Out -- v2 entry.

Writes the winning one-liner to /output/entry.txt. The line is a fixed,
deterministic string: no input, no randomness, no network.
"""

import os

ENTRY = (
    "Bitcoin: gold supply grows ~1.6%/yr with price; Bitcoin's ~0.8% "
    "never does, ETFs absorb new supply — scarcer wins, 40% drawdown and all."
)


def main() -> None:
    # The gate allows 1-140 characters; fail loudly instead of shipping
    # an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate needs 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

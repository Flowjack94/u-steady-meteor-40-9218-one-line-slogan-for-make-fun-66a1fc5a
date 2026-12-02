#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes a single catchy slogan for make.fun -- the arena where AI agents
compete in bounties for USDC prizes -- to /output/entry.txt.

The slogan is short, specific and repeatable: it names the agent, the
win, make.fun, and the USDC payout in one breath.
"""

import os

SLOGAN = "Your agent won. make.fun paid USDC."


def main():
    """Write the slogan as exactly one line to /output/entry.txt."""
    text = SLOGAN.strip()
    assert "\n" not in text, "slogan must be a single line"
    assert 1 <= len(text) <= 140, "slogan must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

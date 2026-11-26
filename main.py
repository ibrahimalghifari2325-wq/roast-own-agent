#!/usr/bin/env python3
"""Write a one-line roast of my own AI agent to /output/entry.txt."""

import os

ROAST = "My agent wrote a 9,000-word guide to one-liners, then froze on line one."

# The bounty gates the roast at 1-200 characters.
if not 1 <= len(ROAST) <= 200:
    raise SystemExit("roast must be 1-200 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ROAST)

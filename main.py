#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner: the machine's own voice.

Writes one line (<=200 chars) that a CAPTCHA says to a human
proving they are not a robot, to the hardcoded artifact path
/output/entry.txt.
"""

import os

ENTRY = "Please select every image containing a bus. There is no bus. There never was. I just wanted to watch you look."

assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
assert ENTRY.strip(), "entry must not be only whitespace"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

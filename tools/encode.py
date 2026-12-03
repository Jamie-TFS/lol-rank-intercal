#!/usr/bin/env python3
"""Turn plain text into INTERCAL Turing Text Model array assignments.

INTERCAL can't just print a string. Each array element is the difference
between the bit-reversed previous character and the bit-reversed next one,
mod 256. This script does that maths so you don't have to.

Usage: encode.py ARRAY "TEXT" [PREV_CHAR_CODE]
"""
import sys


def rev(b):
    return int(f"{b:08b}"[::-1], 2)


def encode(text, prev=0):
    out = []
    for ch in text:
        c = ord(ch)
        out.append((rev(prev) - rev(c)) % 256)
        prev = c
    return out


if __name__ == "__main__":
    arr, text = sys.argv[1], sys.argv[2].encode().decode("unicode_escape")
    prev = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    vals = encode(text, prev)
    # Every fourth line says PLEASE, which keeps the compiler happy
    # (it wants between 1/5 and 1/3 of statements to be polite).
    lines = [f"{arr} <- #{len(vals)}"]
    lines += [f"{arr} SUB #{i} <- #{v}" for i, v in enumerate(vals, 1)]
    for n, line in enumerate(lines):
        print(("\tPLEASE DO " if n % 4 == 3 else "\tDO ") + line)

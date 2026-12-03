#!/usr/bin/env python3
"""Run ./rank on lots of inputs and check it against a plain Python version."""
import subprocess
import sys

TIERS = ["IRON", "BRONZE", "SILVER", "GOLD", "PLATINUM", "EMERALD", "DIAMOND"]
DIGITS = "ZERO ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE".split()


VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def unroman(bars, numeral):
    """Read INTERCAL's output. A '_' above a letter means times 1000."""
    if numeral == "_":
        return 0
    bars = bars.ljust(len(numeral))
    vals = [VALUES[c] * (1000 if bars[i] == "_" else 1) for i, c in enumerate(numeral)]
    return sum(-v if i + 1 < len(vals) and v < vals[i + 1] else v for i, v in enumerate(vals))


def expected(wins, losses):
    total = max(0, wins * 25 - losses * 20)
    if total >= 2800:
        return ["MASTER", total - 2800]
    tier, rem = divmod(total, 400)
    return [TIERS[tier], 4 - rem // 100, rem % 100]


def actual(wins, losses):
    spell = lambda n: " ".join(DIGITS[int(d)] for d in str(n))
    out = subprocess.run(["./rank"], input=f"{spell(wins)}\n{spell(losses)}\n",
                         capture_output=True, text=True, timeout=30).stdout
    lines = out.splitlines()
    lines = lines[lines.index("YOUR RANK IS") + 1:]
    result = [lines[0]]
    i = 1
    while i < len(lines):
        if lines[i] in ("DIVISION", "LP"):
            # Each number is two lines: the overbar line, then the numeral.
            result.append(unroman(lines[i + 1], lines[i + 2]))
            i += 3
        else:
            i += 1
    return result


cases = [(40, 0), (60, 0), (70, 0), (90, 0), (0, 0), (1, 0), (0, 5), (4, 0), (16, 0), (42, 20), (100, 125), (100, 124), (111, 0),
         (112, 0), (200, 100), (300, 200), (400, 100), (999, 500), (2000, 1000)]
fails = 0
for w, l in cases:
    e, a = expected(w, l), actual(w, l)
    ok = e == a
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {w:>4}W {l:>4}L  ->  {' '.join(map(str, a))}" + ("" if ok else f"   (wanted {' '.join(map(str, e))})"))
sys.exit(1 if fails else 0)

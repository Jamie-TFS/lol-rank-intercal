![language: INTERCAL](https://img.shields.io/badge/language-INTERCAL-blueviolet)
![politeness: sufficient](https://img.shields.io/badge/politeness-sufficient-blue)

# lol-rank-intercal

A League of Legends rank calculator written in INTERCAL, the language that refuses to compile your code if you don't say please.

You give it your wins and losses. It tells you your tier, your division and your LP. League divisions are already Roman numerals, and INTERCAL can only print numbers as Roman numerals, so for once the language and the problem actually agree on something.



## The rules it uses

- You start at Iron IV on 0 LP.
- Each win is +25 LP and each loss is -20 LP. Change `.20` and `.21` near the top of `rank.i` if your MMR is different.
- 100 LP per division, four divisions per tier: Iron, Bronze, Silver, Gold, Platinum, Emerald, Diamond.
- 2800 LP or more is Master. Grandmaster and Challenger depend on the ladder, not your LP total, so it doesn't pretend to know.
- It works out your net LP over all your games, not game by game, so it doesn't know about losing at 0 LP.

## Known limits

If your wins times 25 goes over 65,535 (so more than 2,621 wins), INTERCAL runs out of 16 bits and crashes with:

```
ICL000I  (1999)  DOUBLE OR SINGLE PRECISION OVERFLOW
         CORRECT SOURCE AND RESUBNIT
```

"RESUBNIT" is spelled wrong on purpose. It has been since 1972.

## Files

- `rank.i` is the program.
- `tools/encode.py` turns text into Turing Text Model numbers.
- `tools/test.py` runs `./rank` on a bunch of inputs, reads the Roman numerals (overbars included) and checks them against a plain Python version.
- `.github/workflows/test.yml` installs an INTERCAL compiler on GitHub's servers and runs the tests on every push. Somebody at GitHub is paying for this to work btw.

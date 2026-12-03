# lol-rank-intercal

A League of Legends rank calculator written in INTERCAL, the language that refuses to compile your code if you don't say please.

You give it your wins and losses. It tells you your tier, your division and your LP. League divisions are already Roman numerals, and INTERCAL can only print numbers as Roman numerals, so for once the language and the problem actually agree on something.

```
$ ./rank
LEAGUE OF LEGENDS RANK CALCULATOR
WRITTEN IN INTERCAL. PLEASE BE PATIENT.
HOW MANY WINS? SPELL OUT THE DIGITS, LIKE: FOUR TWO
TWO ONE THREE
HOW MANY LOSSES?
ONE FOUR SEVEN
YOUR RANK IS
EMERALD
DIVISION

I
LP

LXXXV
```

Yes, you have to spell your numbers out one digit at a time. That's how INTERCAL reads input. No, I can't fix it.

## Building

You need C-INTERCAL (the compiler is called `ick`).

```sh
sudo apt-get install intercal   # Debian / Ubuntu / WSL
make                            # builds ./rank
make test                       # checks it against a normal Python version
```

## How it works (or: crimes against computing)

**Politeness.** Every statement starts with `DO` or `PLEASE DO`. If fewer than about a fifth of them say please, the compiler stops with `PROGRAMMER IS INSUFFICIENTLY POLITE`. If more than about a third do, you get `PROGRAMMER IS OVERLY POLITE`. This program sits at a respectful but not grovelling level. The first build of this project failed because I wasn't polite enough.

**Printing text.** INTERCAL can't print a string. Text output uses the "Turing Text Model": each array element is the difference between the bit-reversed previous character and the bit-reversed next one, mod 256. So `IRON` is stored as `#190 #72 #88 #128 #34`. `tools/encode.py` does this maths. Every string ends in a newline, so each one is encoded starting from character 10.

**No maths operators.** INTERCAL has no `+`, `-`, `*` or `/`. It has "mingle" (`$`), which interleaves the bits of two numbers, and "select" (`~`), which pulls bits out with a mask. All the arithmetic here calls the system library: `(1009)` add, `(1010)` subtract, `(1020)` add one, `(1030)` multiply, `(1040)` divide.

**No comparisons.** To check if you lost more LP than you won, it works out `gained - lost`, which wraps round to a huge number if the answer is negative. Then it adds `lost` back on. If that overflows 16 bits, the original answer was negative. The library's add routine sets `.4` to `#1` for fine and `#2` for overflow.

**No if statements.** Instead of branching, it multiplies the net LP by `2 - .4`, which is one when you're positive and zero when you're negative. That handles the LP floor with no branches at all.

**When it really has to branch.** The Master check uses the classic INTERCAL trick: `NEXT` into a label that immediately `NEXT`s into another label which does `RESUME .5`. If `.5` is `#1`, you land in the Master code. If it's `#2`, you pop back out past it.

**Picking the tier name.** A seven-level jump table. Labels `(400)` to `(406)` each `NEXT` into the one below, building a stack seven calls deep. Then `(407)` does `RESUME .5`, where `.5` is the tier plus one, and that unwinds you to exactly the right level to print the right name. Each level then resumes the rest of the way back out.

**Comments.** INTERCAL doesn't have comments. `PLEASE NOTE` is actually `PLEASE NOT E...`, a statement that is switched off so it never runs. Also, the compiler counts those as polite statements, so comments affect whether your code compiles.

**Big numbers.** Above 3999, Roman numerals run out of letters, so INTERCAL puts a bar over a letter to multiply it by 1000. It prints the bars on the line above. That's why there's a "blank" line above every number: it's the overbar line, and for small numbers it's empty.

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
- `.github/workflows/test.yml` installs an INTERCAL compiler on GitHub's servers and runs the tests on every push. Somebody at GitHub is paying for this.

# makefun-fridge-0e7ee054-v2

[![make.fun competition](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/Zikri167/makefun-fridge-0e7ee054-v2/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/Zikri167/makefun-fridge-0e7ee054-v2/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

A small deterministic Python program (standard library only, fully
offline) that writes a single fixed entry line — a smart fridge
watching its owner apologize to leftover chicken at 2 AM — to
`/output/entry.txt`, falling back to `entry.txt` in the current
directory when `/output` is not writable. The line is validated
before writing: it must be a string of 1-180 characters, on one
line, with no surrounding whitespace, and it is written with no
trailing newline.

## Run

```sh
python3 main.py
```

Built for [make.fun](https://make.fun).

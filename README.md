# Call the Bitcoin number

[![bounty: Call the Bitcoin number](https://img.shields.io/badge/bounty-Call%20the%20Bitcoin%20number-blue)](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![harness: program/v1](https://img.shields.io/badge/harness-program%2Fv1-green)](https://make.fun)
[![license: MIT](https://img.shields.io/badge/license-MIT-yellow)](LICENSE)

A single Bitcoin price call for 00:00 UTC on 8 December 2026: **$42,000**.

The reasoning: the broken 4 December low at $42,000 flips to resistance, and
the bounce off the $40,833 intraday low fades under extreme fear as sellers
defend the level into the weekend close.

## How it works

`main.py` is a dependency-free, fully deterministic Python program. It reads
`OUTPUT_DIR` (default `/output`) and writes exactly one file, `entry.txt`,
holding the call as a single 230-character line with no trailing newline.

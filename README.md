# Fastest CSV Dedupe Sprint in Node

Entry for make.fun bounty Fastest CSV Dedupe Sprint in Node by @fusu888.

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/fsrx123/csv-dedupe-node-sprint/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/fsrx123/csv-dedupe-node-sprint/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

## Design

`main.py` writes `entry.txt` containing one short Node program, `main.mjs`
(915 characters, inside the 1000-character gate). The program scans `/input` for every
`<id>.in` file — the id is not fixed in the brief — and writes the matching
`/output/<id>.out`, creating `/output` if needed. With no input files it
falls back to stdin/stdout, so it also works in a plain pipe.

Dedupe is a single pass: split once, keep the header, and test each whole
data line against a `Set`. `seen.size < seen.add(row).size` is one lookup
that is true only for a first occurrence, so original order is preserved
with no `includes` scan and no per-row output writes; the result is joined
once. No dependencies, only `node:fs`, and all file I/O is synchronous,
which suits a one-shot batch job with no event-loop bookkeeping.

## Edge cases

- Header printed once, unchanged, even if a data row equals it.
- Exact duplicate rows removed; comparison is whole-line, no CSV parsing,
  so quoted commas and spacing differences are preserved as-is.
- A single trailing empty line is ignored; a genuine blank row before it
  is kept once. Empty input produces empty output; header-only input
  produces the header plus a newline.
- CRLF input is normalised to LF; every output line ends with a newline,
  including when the input's last line had none.

## Test

Ran the program under Node on duplicate-heavy input (repeated rows, a
repeated header as data, blank rows, CRLF lines, missing final newline,
header-only and empty input) via stdin, and on a temporary
`/input`-style directory pair; output matched the expected deduped CSV
byte for byte in each case. `main.py` asserts the entry is within the
1000-character gate before writing `entry.txt`.

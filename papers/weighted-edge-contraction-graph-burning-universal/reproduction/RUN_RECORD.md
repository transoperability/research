# RUN_RECORD — SELF-25064290-H40 (1.0.1)

- **Date (KST):** 2026-12-26
- **Python:** 3.11.2
- **OS:** Linux 6.12.105+
- **Release status:** `1.0.0` (draft revision)
- **Merges:** Absorbs `SELF-25064290-H30` (edge-addition monotonicity corollary) and `SELF-25064290-H32` (`(+1,+1)` budget/horizon shift remark) into `SELF-25064290-H40`.

## Exact Dual-Mode Verification

Commands executed inside package root:
- `python3 -I -B verify.py` -> exit `0`, stderr bytes `0`
- `python3 -I -B -O verify.py` -> exit `0`, stderr bytes `0`
- Byte-identical stdout & stderr across both modes (`DIFF=0`, `EDIFF=0`).

- `verify.py` SHA-256: `07a121f0fb6f04ebfccde32002ba4128bda064e1f7da3a53ba28ca2ac7ded836`
- `verify.py` AST imports: `['heapq', 'itertools', 'random']`
- Stdout SHA-256: `67bcf60c8ebe5c1ce06b20be388f08aaff8177ec27b7ecc4968b2b3dd7868d33`
- Summary line: `CHECKS=726 FAILURES=0 LIFT_SUCCESS=250/250`

### Full stdout (verbatim)
```
CHECKS=726 FAILURES=0 LIFT_SUCCESS=250/250
```

## Typesetting (`pdflatex`)

- Passes: 3
- Output: `main.pdf` — 3 pages (A4, two-column), `285493` bytes
- Overfull hboxes: `0`
- Undefined references/citations: `0`
- `main.tex` SHA-256: `6e50f554d197fc6dd29dfed869542b038a0ec624deb5e051989da04371893d87`
- `main.pdf` SHA-256: `0e39ecccd52af1d588f7b5b54016a2044d8664fd7aaa1d8f53401aa7557826dd`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25645323
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

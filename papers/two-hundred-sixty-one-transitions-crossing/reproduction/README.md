# Two Hundred Sixty-One Transitions (1.0.2)

**Title:** Two Hundred Sixty-One Transitions: Crossing Order 6000, Reset Width Records 36 and 37, Pre-Jump Peak 183, and Quadruple Period-121 Run  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Concept DOI:** `doi:10.5281/zenodo.25546431`  
**Previous version (v1.0.0):** `doi:10.5281/zenodo.25546432`  
**Sites:** https://www.transoperability.com/ | https://www.transoperability.org/  
**Keywords:** exact rational arithmetic, breakdown staircase, macro-block periodicity, finite differences

## Contents
- `main.pdf` — 3-page A4 compiled manuscript.
- `main.tex` — LaTeX source (metadata keywords aligned with `CITATION.cff` and this README).
- `fig1_h173.png` — Recorded reset-window endpoint span `L_res(o)` (`o = 210..261`) and exact tail slope `(2*orders + plateaus)/orders` minus `247/121` (`o = 210..260`).
- `verify_h173.py` — Pure standard-library exact rational verifier (zero floating-point, zero `assert`, read-and-print only; strict CLI parsing and `--negative` mutation control added in v1.0.2).
- `CITATION.cff` — Citation metadata (`type: article`, placeholder DOI).
- `CHANGELOG.md` — Summary of v1.0.1 and v1.0.2 edits following post-release review.
- `SHA256SUMS` — SHA-256 checksums of all package files.

## Verification Scope
Check 1 certifies outer positive brackets (`c_min - 1`, `c_max + 1`) and three interior nonpositive probes (left, midpoint, right) at each recorded jump pair `(m_o - 1, m_o)` for `1 <= o <= 261`. Check 2 certifies next-gap clearance at `k + 1` at the same three probes and exhaustively verifies the start boundary `(6, 2)` over `c in [8, 16]` with outer brackets `7` and `17`. Unprobed interior `c` values (Conjecture 5) and intermediate non-jump orders `m_o < m < m_{o+1}` (Conjecture 4) are not exhaustively scanned.

## Usage
Run with isolated Python (`python3 -I -B`). Unknown arguments print usage to stderr and exit with status `2`.

```bash
python3 -I -B verify_h173.py --part 1     # transitions 0:90 + start boundary m=6
python3 -I -B verify_h173.py --part 2     # transitions 90:180
python3 -I -B verify_h173.py --part 3     # transitions 180:216
python3 -I -B verify_h173.py --part 4     # transitions 216:251
python3 -I -B verify_h173.py --part 5     # transitions 251:261 + Checks 3-5
python3 -I -B verify_h173.py --negative   # mutation control (expects FAIL, exit 1)
python3 -I -B verify_h173.py --help       # show usage and exit 0
```

Measured single-core runtime: `--part 5` (the heaviest slice) takes roughly 3–4 minutes; the full 261-pair run (`python3 -I -B verify_h173.py`) takes proportionally longer. The `--negative` mutation control runs in under a second and expects exit code `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25590451

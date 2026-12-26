# The Eight-Plateau Breakdown Staircase and Refutation of the Length-11 Trigger Law for Blow-Up Defect Ratios

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `https://orcid.org/0009-0007-6512-3326`)  
**Version:** 1.0.3 (2026-12-24)  
**Concept DOI:** `10.5281/zenodo.25535537`  
**Previous version (v1.0.2):** `10.5281/zenodo.25564896`  
**License:** CC-BY-4.0

## Overview

This archive contains the manuscript, figure, and pure standard-library exact rational verifiers establishing the complete eight-plateau breakdown staircase of the top-gap parameter $k_{\max}(m)$ (maximal over all $k$ for the truncated search $c - k \in [2, 49]$) across all 85 finite-difference orders $6 \le m \le 90$ for the blow-up defect ratio sequence $k\,g_c + f_{c-k,c}$.

## Main Results

- **Theorem 1 (Eight-Plateau Breakdown Staircase, $6 \le m \le 90$).** Across all 85 orders $6 \le m \le 90$, the exact maximal failing gap (for $c - k \in [2, 49]$) follows $k_{\max}(m) = 2m - 10 + o$ with plateau offsets $o = 0, \dots, 7$ on the intervals $[6,9], [10,16], [17,24], [25,34], [35,47], [48,64], [65,84], [85,90]$, and the next gap $k_{\max}(m)+1$ is strictly positive on every audited window.
- **Theorem 2 (Refutation of the Length-11 Trigger and Reset-3 Laws).** Jumps occur at $m \in \{10, 17, 25, 35, 48, 65, 85\}$. The pre-jump window lengths are $(11, 11, 11, 12, 13, 15, 18)$—failing immediately at $m=33$, where $L(33)=11$ produces no jump at $m=34$. The reset window lengths are $(3, 3, 3, 2, 2, 3, 4)$, refuting any universal reset to $3$.
- **Proposition 3 (Interior Plateau Durations and Failure of Quadratic Extrapolation).** The six complete interior plateau durations are $(7, 8, 10, 13, 17, 20)$. The five-point coincidence $D_o = 7 + \binom{o}{2}$ matches $1 \le o \le 5$ exactly, predicting $D_6 = 22$ (jump at $m=87$), but fails at $o=6$, where the actual jump occurs two orders earlier at $m=85$ ($D_6 = 20$).

## Contents

- `main.tex` — LaTeX source (`extarticle`, 9pt, A4).
- `main.pdf` — Compiled manuscript (3 pp., A4).
- `fig1_h135.png` — Two-panel 300 DPI figure showing the sawtooth window length $L(m)$ and plateau duration comparison.
- `verify_h135.py` — Pure standard-library (`fractions.Fraction`, `math`) exact rational verifier with zero floating-point operations, zero `assert` statements, zero file writes, and a built-in `--negative` self-check.
- `verify_allk_h135.py` — Pure standard-library certified-integer verifier proving maximality of $k_{\max}(m)$ across all $k > k_{\max}(m)$ and $d = c - k \in [2, 49]$ for $6 \le m \le 90$ ($\max c^*(m,d) = 6{,}828$, $7{,}745{,}160$ remaining pairs certified positive).
- `CHANGELOG.md` — Revision history.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all package files.

## Reproducibility

```bash
python3 -I -S -B verify_h135.py
python3 -I -B -O verify_h135.py
python3 -I -S -B verify_h135.py --negative   # self-check: exits 0 when perturbation is caught
python3 -I -S -B verify_allk_h135.py
sha256sum -c SHA256SUMS
```

Both default verifier modes produce byte-identical output ending with `SUMMARY: 5/5 checks PASSED`. Passing `--negative` runs a built-in self-check that perturbs `m=85` and exits `0` upon catching the mismatch (unlike exit-`1` negative-control conventions).

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI: https://doi.org/10.5281/zenodo.25535537 (previous version v1.0.2: https://doi.org/10.5281/zenodo.25564896)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25581829

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25581829

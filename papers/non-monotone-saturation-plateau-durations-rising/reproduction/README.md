# Non-Monotone Saturation of Plateau Durations and Rising Pre-Jump Ceilings Through Order 240

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `https://orcid.org/0009-0007-6512-3326`)  
**Website:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.2 (post-release review of v1.0.1)  
**Concept DOI:** `10.5281/zenodo.25535623`  
**Previous version (v1.0.1):** `10.5281/zenodo.25555698`  
**License:** CC-BY-4.0

## Overview

This archive extends the exact rational analysis of the blow-up defect ratio breakdown staircase $k_{\max}(m) = 2m - 10 + o(m)$ from order $m = 90$ to order $m = 240$ (14 plateaus, 13 exact jump transitions), within the stated search range $k \le k_0(m) + 6$ and $2 \le c - k \le 220$. It answers Question 2 through $m = 240$ and gives new data on Questions 1 and 3: $D_1, \dots, D_{12}$ are not monotone and do not follow the quadratic law, with $D_9, \dots, D_{12} \in \{24, 25\}$, while the pre-jump window length is non-decreasing from $11$ to $35$. Global positivity outside the stated search range and asymptotic behavior as $o \to \infty$ remain open.

## Main Results

- **Theorem 1 (Fourteen-Plateau Staircase, $6 \le m \le 240$, within $k \le k_0(m)+6$, $2 \le c-k \le 220$).** Exact unit-step jumps occur at $\mathcal{J}_{13} = \{10, 17, 25, 35, 48, 65, 85, 107, 131, 156, 180, 204, 229\}$, with every pre-jump window, reset window, and outer strict-positivity bracket verified in $\mathbb{Q}$, and every higher gap $k_0(m)+1 \le k \le k_0(m)+6$ verified positive over $2 \le c - k \le 220$ by certified $1200$-bit integer interval bounds.
- **Theorem 2 (Non-Monotonicity and Saturation of Plateau Durations).** The twelve complete interior durations are $(7, 8, 10, 13, 17, 20, 22, 24, 25, 24, 24, 25)$, with first differences $(+1, +2, +3, +4, +3, +2, +2, +1, -1, 0, +1)$. This refutes monotonicity ($D_{10} = D_{11} = 24 < 25 = D_9$) and decisively refutes the low-order quadratic $7 + \binom{o}{2}$ (which predicts $D_{12} = 73$ rather than $25$). The empirical jump density across the four observed plateaus $o \in \{9,10,11,12\}$ is $4/98 = 2/49 \approx 0.0408$, consistent with, but not proving, an asymptotic slope above $2$ ($2 + 2/49 \approx 2.041$).
- **Proposition 3 (Monotone Pre-Jump Ceiling vs. Oscillating Reset Length).** Pre-jump window lengths are non-decreasing: $(11, 11, 11, 12, 13, 15, 18, 21, 25, 29, 30, 33, 35)$, while reset lengths oscillate inside $\{2, 3, 4, 5, 6\}$: $(3, 3, 3, 2, 2, 3, 4, 2, 3, 6, 5, 4, 6)$.

## Contents

- `main.tex` — LaTeX source (`extarticle`, 9pt, A4).
- `main.pdf` — Compiled manuscript (3 pp., A4).
- `fig1_h136.png` — Two-panel 300 DPI figure showing duration saturation and ceiling/reset growth.
- `verify_h136.py` — Pure standard-library (`fractions.Fraction`, `math.comb`, `sys`) exact rational verifier for the 13 jump pairs and boundary orders ($m = 6, 240$). Preserved byte-identical from v1.0.1.
- `verify_allorders_h136.py` — Pure standard-library certified-integer ($1200$-bit interval) verifier covering all $235$ orders $6 \le m \le 240$ over $k_0 \le k \le k_0 + 6$ and $2 \le c - k \le 220$. Preserved byte-identical from v1.0.1.
- `CHANGELOG.md` — Revision history.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all package files.

## Reproducibility

```bash
python3 -I -S -B verify_h136.py
python3 -I -B -O verify_h136.py
python3 -I -S -B verify_allorders_h136.py
sha256sum -c SHA256SUMS
```

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI: https://doi.org/10.5281/zenodo.25535623 (previous version v1.0.1: https://doi.org/10.5281/zenodo.25555698)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25563773

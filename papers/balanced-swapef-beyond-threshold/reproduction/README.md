# Exact Swap-Envy Extremals and Supercritical Balanced Fair Division Beyond the q = 2t + 1 Threshold

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.0 (December 2026)
- **DOI:** `doi:10.5281/zenodo.25616876`

## Overview

This package contains the manuscript and standalone exact-arithmetic verification code for *Exact Swap-Envy Extremals and Supercritical Balanced Fair Division Beyond the $q = 2t + 1$ Threshold*.

Key results verified in this release:
1. **Theorem 3.3 ($q = 2t + 2$ exact extremal):** $M(2t + 2, t) = M^*(2t + 2, t) = 2t + 3$ for every integer $t \ge 1$, proved via cross-$(t+1)$-intersecting reduction, left-shifting, a complement-pairing deficit identity $2\binom{2t}{t}^2 - \binom{2t}{t+1}^2 > 0$, and an exact half-space gain--loss identity.
2. **Theorem 4.1 (Finite-$n$ balanced $t$-swapEF existence at $q = 2t + 2$):** Combining $M(2t+2, t) = 2t + 3$ with the Lopsided Lovász Local Lemma certifies balanced $t$-swapEF existence for $n \le 4, 13, 133, 1{,}546, 19{,}132$ agents at $t = 1, 2, 3, 4, 5$ and asymptotically for $n = \Theta(16^t / t^{3/2})$.
3. **Theorem 5.1 ($q = 2t + 3$ failure of star optimality and exact $M(5,1) = 26$):** The Frankl odd-majority ball achieves $(2t+3)^2 + 1$, strictly exceeding the $(2t+1)$-star size $\binom{2t+5}{2}$ by $2t^2 + 3t > 0$ for all $t \ge 1$; exhaustive shifted-family certification establishes $M(5,1) = 26$ and balanced $1$-swapEF existence for $n \le 3$ at $q = 5$.
4. **Theorems 6.1 and 6.2 (General supercritical upper bounds):** Pointwise antipodal Katona circle bound $M(q,t) \le \lfloor \frac{q-2t}{2q}\binom{2q}{q}\rfloor$ and sharper Haemers spectral ratio bound on the distance-$[1,t]$ Johnson graph using exact integer Eberlein polynomial eigenvalues.

## Package Contents

- `paper/main.tex` — LaTeX source of the manuscript
- `paper/main.pdf` — Compiled PDF manuscript
- `verification/verify_swapef_beyond_threshold.py` — Standalone Python 3.9+ exact-integer/rational verifier (standard library only, zero floating-point arithmetic, zero `assert` statements)
- `README.md` — This file
- `SHA256SUMS.txt` — SHA-256 checksums for all files in the package (excluding itself)

## Reproduction

Run the verifier in standard and optimized isolated modes (outputs are byte-identical):

```bash
python3 -I -S -B -W error verification/verify_swapef_beyond_threshold.py
python3 -O -I -S -B -W error verification/verify_swapef_beyond_threshold.py
```

Run the negative self-test (verifies rejection of the refuted star-optimality claim $M(5,1) \le 21$, exits with code `2`):

```bash
python3 -I -S -B -W error verification/verify_swapef_beyond_threshold.py --negative
```

Verify checksums:

```bash
sha256sum -c SHA256SUMS.txt
```

## Closing Statements

**Use of AI tools.** AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

**Acknowledgments.** The author thanks the authors of the works cited here, whose results this paper builds on.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616876

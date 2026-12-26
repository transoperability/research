# Complete Pell-Equation Classification of Sporadic Single-Orbit Rescues and Total Characterization of One-Vertex A-Splitting

**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326

## Overview

This release package contains the manuscript and pure-rational verification script giving a complete, bijective classification of all coprime pairs $(p, q)$ ($p > q \ge 2$) for which the two-block Lorentzian boundary matrix $M_{p,q}(a,b)$ ($ab = \frac{pq}{(p-1)(q-1)}$) admits a one-vertex $A$-split realization in the diagonally scaled cut cone $\mathrm{DCUT}_{p+q}$:

1. **Exact Pell-Equation Classification of Sporadic Exceptions in $F(q)$ (Theorem 3.1):** Let $(H_n, P_n)$ be the Pell--Lucas and Pell sequences defined by $H_n + P_n\sqrt{2} = (1+\sqrt{2})^n$. A coprime pair $p > q \ge 2$ with $p \bmod q \in F(q)$ admits a one-vertex $A$-split realization if and only if $p \equiv q - 1 \pmod q$ and $(p, q)$ belongs to the exact two-branch Pell--divisor family $\mathcal{E}_{\mathrm{Pell}} = \mathcal{E}_{\mathrm{even}} \sqcup \mathcal{E}_{\mathrm{odd}}$:
   - Even branch ($n = 2j \ge 4$): $p = 2 P_{2j-1}^2$, $q = g H_{2j}$, $m = g P_{2j}$, $k = P_{2j-1} H_{2j-1}$ for any proper divisor $1 \le g < H_{2j-2}$ of $H_{2j-2}$;
   - Odd branch ($n = 2j+1 \ge 5$): $p = H_{2j}^2$, $q = 2 g P_{2j+1}$, $m = g H_{2j+1}$, $k = H_{2j} P_{2j}$ for any proper divisor $1 \le g < P_{2j-1}$ of $P_{2j-1}$.
   Every member is realized on a single balanced cut orbit ($J_A = 1$).
2. **Minimality, Unbounded Multiplicity, and Total Characterization (Corollaries 3.2 and 4.1):** The minimal sporadic pair is $(p, q) = (50, 17)$ ($n = 4, g = 1$), the first multi-branch level is $n = 8$ ($p = 57122$, $k = 40391$) yielding five distinct $q$-values from the five proper divisors of $H_6 = 99$, and combining $\mathcal{E}_{\mathrm{Pell}}$ with the residue-class complement $p \bmod q \notin F(q)$ yields the complete if-and-only-if characterization of one-vertex $A$-splitting for all coprime $p > q \ge 2$.

## Package Contents

- `pell-classification-one-vertex-asplit.pdf` — Compiled manuscript (PDF).
- `pell-classification-one-vertex-asplit.tex` — LaTeX source of the manuscript.
- `verify_pell_classification.py` — Pure-`Fraction` exact rational verifier (Python 3 stdlib only, zero floats, zero `assert` statements).
- `RUN_RECORD.txt` — Build, PDF metadata, and dual-mode verification record.
- `SHA256SUMS` — SHA-256 checksums for package files.
- `CITATION.cff` — Citation metadata.
- `LICENSE` — License terms (CC-BY-4.0 / MIT).

## Reproducing the Verification

```bash
python3 -I -S -B verify_pell_classification.py
python3 -I -S -B -O verify_pell_classification.py
python3 -I -S -B verify_pell_classification.py --negative   # exits with status 2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404712

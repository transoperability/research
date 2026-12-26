# The Exact Drop-3 Phase Transition and Multi-Layer Type II Extremizers on Positive Syzygy Boxes

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0  
**DOI:** `10.5281/zenodo.25466913`  
**License:** CC-BY-4.0

## Overview

This release package contains the manuscript, publication figure, exact rational verification suite, and citation metadata for *The Exact Drop-3 Phase Transition and Multi-Layer Type II Extremizers on Positive Syzygy Boxes*.

- **Theorem 2.1 (Exact Drop-3 Phase Transition):** For every fixed Cohen–Macaulay type $t \ge 1$ and every $m \ge \max(t+4, 2t+1)$, $U_{m,t} := O_m \setminus \{2m-t\}$ has $t(U_{m,t}) = t$, unbounded embedding dimension $e(U_{m,t}) = m - 1 \to \infty$, and exact Apéry pairing drop $\Delta_m(U_{m,t}) = 3$ at $\delta = 2m$, realizing $m - 3$ doubly punctured ceiling holes with simultaneous rank-$0$ Cauchy–Lorentz Gram extinction on $V + e_0 = (4, 1^{m-2})$.
- **Theorem 3.1 (Multi-Layer Type II Extremizers):** For every $r \ge 3$ and $\ell \ge 1$, $S_{r,\ell}$ attains $e = 2t - 1$ and $\Delta_{2r}(S_{r,\ell}) = 2$ in Type II with unbounded Frobenius depth $g_F = (2\ell + 1)r \to \infty$.
- **Theorem 3.2 (Exhaustive $g_F \le 21$ Census):** Across all $5{,}343$ primitive numerical semigroups with $g_F \le 21$, exactly $9$ Type II extremizer pairs ($9$ optimal-shift events) exist for $t \ge 4, e = 2t - 1$, including the first multi-layer onset at $g_F = 20$ and the first non-multiplicity onset ($m = 14 > a_0$) at $g_F = 21$.

## Reproducing the Verification

The standalone verifier uses only Python's standard `fractions.Fraction` and `sys` modules (zero floating-point operations, zero `assert` statements):

```bash
# Default suites (Suites 1-4)
python3 -I -S -B verify_drop3collapse.py

# Optimized mode (byte-identical output)
python3 -I -S -B -O verify_drop3collapse.py

# Negative control (must exit with code 2)
python3 -I -S -B verify_drop3collapse.py --negative

# Exhaustive g_F <= 21 census (5,343 semigroups)
python3 -I -S -B verify_drop3collapse.py --full
```

## Package Contents

- `drop3collapse_1.0.0.pdf` — Compiled manuscript PDF
- `drop3collapse_1.0.0.zip` — Self-contained source archive (`main.tex`, `fig_drop3collapse.pdf`, `make_fig_drop3collapse.py`, `verify_drop3collapse.py`, `CITATION.cff`, `README.md`, `drop3collapse_1.0.0.pdf`, `SHA256SUMS.txt`)
- `verify_drop3collapse.py` — Standalone exact rational verifier
- `README.md` — This file
- `SHA256SUMS.txt` — SHA-256 checksums for all release artifacts

## Acknowledgements and Disclosure

The author thanks the authors of the works cited here, whose results this paper builds on. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466913

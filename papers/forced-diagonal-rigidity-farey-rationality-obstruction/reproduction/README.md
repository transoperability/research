# Forced Diagonal Rigidity, Farey-Rationality Obstruction, and Exact Variance-Interval Classification for Three-Block Boundary Lorentzian Matrices

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.0

## Overview
This release package contains the manuscript, compiled PDF, and exact rational verification script for three-block equicorrelated boundary Lorentzian matrices $M_{p_1,p_2,p_3}(a_1,a_2,a_3) \in \partial\mathcal{L}_n^+$ and their membership in the diagonally scaled cut cone $\mathcal{D}\mathrm{CUT}_n$.

Key results verified in this package:
1. **Theorem 1 (Forced Diagonal Rigidity & Farey-Box Obstruction for $p_1 = 2$):** Without any symmetry assumption on $D \succ 0$ or the cut measure, every realization $M = DCD$ forces constant diagonal weights across $A_2 \sqcup A_3$, mandatory $A_1$-separation, exact second moments for $(r_2, r_3)$, and rationality of $\rho = (-h_3)/(-h_2) = u/v$ inside the finite Farey box $1 \le u \le p_3$, $1 \le v \le p_2$.
2. **Theorem 2 (Exact Discrete Variance-Interval Classification for $p_1 = 2$):** Necessary and sufficient condition via the discrete variance interval $[(\mu - r_-)(r_+ - \mu), (\mu - r_{\min})(r_{\max} - \mu)]$ on lattice lines $u r_2 + v r_3 = c$, with explicit $\le 3$-orbit realizations and universal 2-orbit realizability at all integer parameters $(h_2, h_3)$ (Corollary 1).
3. **Proposition 3 (Pure Block-Symmetric Coprime Family for $p_1 \ge 3$):** Infinite family of pairwise coprime triples $(p_2+p_3, p_2, p_3)$ realized with pure $S_{p_1}\times S_{p_2}\times S_{p_3}$-symmetric scaling on two cut orbits.

## Reproduction
Run the pure-`Fraction` verifier (Python 3.9+, standard library only):

```bash
python3 -I -S -B verify_threeblock_rigidity.py
python3 -I -S -B -O verify_threeblock_rigidity.py
python3 -I -S -B verify_threeblock_rigidity.py --negative
```

Expected behavior:
- Normal (`-I -S -B`) and optimized (`-I -S -B -O`) modes produce byte-identical output and exit with status `0`.
- Negative control (`--negative`) catches the deliberate $1/100$ weight perturbation and exits with status `2`.

## Files
- `three-block-rigidity-farey-variance.tex` — LaTeX source
- `three-block-rigidity-farey-variance.pdf` — Compiled PDF
- `verify_threeblock_rigidity.py` — Exact rational (`fractions.Fraction`) verifier
- `README.md` — Package overview and reproduction instructions
- `RUN_RECORD.txt` — Build, PDF, and verification checksum record
- `CITATION.cff` — Citation metadata
- `LICENSE` — MIT License
- `SHA256SUMS` — SHA-256 checksums for all release files

## AI Use Disclosure
AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404772

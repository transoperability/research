# Circular-to-Linear Reduction and the Two- and Three-Puncture Hypercube Hierarchy in Randomized Littlestone Learning (Version 1.0.3)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)  
**Links:** [https://www.transoperability.com/](https://www.transoperability.com/) | [https://www.transoperability.org/](https://www.transoperability.org/)

## Summary
This package accompanies the Version 1.0.3 manuscript (December 25, 2026; post-release review revision of v1.0.2) establishing exact rational formulas under the standard maximization recursion for `RL`:
1. Circular $j$-interval concept classes $\mathcal{C}_j(m)$ under both symmetric and $p$-biased adversaries via a reduction to linear $j$-interval unions $U_j(m-1)$.
2. The universal 2-puncture hypercube law $\mathrm{RL}(\{0,1\}^n \setminus \{u,v\}) = \frac{n}{2} - 2\cdot 2^{-n}$ for all $n \ge 2$ (all coordinates optimal for $n \ge 3$ and for $n=2, d_H=2$; only the differing coordinate admissible for $n=2, d_H=1$).
3. The universal 3-puncture hypercube law $\mathrm{RL}(\{0,1\}^n \setminus P) = \frac{n}{2} - 3\cdot 2^{-n}$ for all $n \ge 3$ ($0$ for $n=2$): every coordinate is optimal when $d \ge 3$; when $d=2$, only the two disagreeing coordinates are optimal for $n=3$ and every coordinate is optimal for $n \ge 4$.

## Contents
- `paper/main.tex` — LaTeX source for the Version 1.0.3 manuscript.
- `paper/main.pdf` — Compiled PDF.
- `verification/verify.py` — Pure-integer / `fractions.Fraction` exact rational verifier (dual-mode `-O` parity; rejects unexpected command-line arguments; 2 negative controls built in).
- `witnesses/circular_puncture_witnesses.json` — Exact rational witness table for `C_1(m)` and `U_1(m-1)` (byte-identical to v1.0.2).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify.py
python3 -I -S -B -O -W error verification/verify.py
```

Note: `verification/verify.py` checks `p`-biased circular-to-linear reduction for `j in {1, 2}` and `p in {1/3, 2/3}` (`p_circ=28`); `j >= 3` in the `p`-biased case is not checked by the script.

Concept DOI: https://doi.org/10.5281/zenodo.25316695  
Previous public versions: v1.0.2 (https://doi.org/10.5281/zenodo.25602334), v1.0.1 (https://doi.org/10.5281/zenodo.25548457), v1.0.0 (https://doi.org/10.5281/zenodo.25316696)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25630121

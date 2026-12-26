# Global Linear Upper Bound on the Odd-Cycle Luce-Mixture Trisecant Curve

**Version:** 1.0.0 (19 December 2026)  
**Author:** Henry Chan Jung — B2AGI · TRANSOPERABILITY · ORCID [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
**Sites:** https://transoperability.com · https://transoperability.org

## Main Result
For every $v > 1$, the unique trisecant solution $W_*(v)$ of the odd-cycle Luce-mixture balance equation $\Phi(W, v) = 1$ satisfies
$$W_*(v) < (10 + 4\sqrt{6})v - \left(2 + \frac{7}{6}\sqrt{6}\right).$$

## Contents
- `paper/main.pdf`: Compiled 4-page A4 manuscript (0 warnings, 0 overfulls).
- `paper/main.tex`: LaTeX source.
- `paper/fig_global_bound.pdf`: Vector figure plotting $y_*(t)$ vs $y_b(t)$ and the three certified proof regimes.
- `verification/verify_global_negativity.py`: Standalone read-only exact rational verifier (standard library only: `fractions`, `math`, `sys`; zero floats, zero asserts, zero file writes; Python 3.9+).
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduce
```bash
python3 -I -B verification/verify_global_negativity.py
python3 -I -B verification/verify_global_negativity.py --negative-control neg1
python3 -I -B verification/verify_global_negativity.py --negative-control neg2
python3 -I -B verification/verify_global_negativity.py --negative-control neg3
```

## Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404923

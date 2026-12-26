# Full-Range Outlier Realizability, Even-GCD 2-adic Carry Ladders, and Multi-Negative Bounded-Weight Heights on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY; https://www.transoperability.com/ · https://www.transoperability.org/; ORCID 0009-0007-6512-3326)  
**Version:** 1.0.2 (`doi:10.5281/zenodo.25546591`, Previous version: `doi:10.5281/zenodo.25510653`)  
**License:** CC-BY-4.0

## Overview

This reproduction archive accompanies Version 1.0.2 of the manuscript (updated following post-release review of Version 1.0.1, `doi:10.5281/zenodo.25510653`). It provides the LaTeX source, vector figure, compiled PDF, citation metadata, run record, SHA-256 manifest, and standalone exact rational verification script `verify_fullrange_2adic.py`.

## Contents

- `fullrange-outlier-2adic-multinegative_1.0.2.pdf` — Compiled manuscript (6 pages).
- `main.tex` — LaTeX source for Version 1.0.2.
- `fig_fullrange_2adic.pdf` — Vector figure (Figure 1, updated Panel (a) matching exact verifier benchmark values and Panel (b) 2-adic staircase for $G = 16$).
- `verify_fullrange_2adic.py` — Zero-dependency pure-Python exact rational verifier (`fractions` and `sys` only, zero floating-point arithmetic, zero `assert` statements; unchanged from Version 1.0.1).
- `CITATION.cff` — Machine-readable citation metadata (CFF 1.2.0).
- `RUN_RECORD.txt` — Exact verification and build transcript.
- `SHA256SUMS.txt` — SHA-256 checksums for all archive members (excluding itself).

## Exact Verification Commands

```bash
python3 -I -S -B -W error verify_fullrange_2adic.py
python3 -I -S -B -O -W error verify_fullrange_2adic.py
python3 -I -S -B -W error verify_fullrange_2adic.py --negative
```

Expected outcomes:
- Both normal (`-I -S -B -W error`) and optimized (`-I -S -B -O -W error`) modes exit with code `0`, empty `stderr`, and byte-identical `stdout`:
  `ALL_CHECKS_PASSED: total_checks=65, full_rank_dets=14, sumsets=17, negative_controls=56`
- Negative-control mode (`--negative`) exits with code `2`.

## Changes from Version 1.0.1

Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25510653`):
1. Added the background divisibility hypothesis $d = \gcd(p_{\mathrm{bg}}, b_2, \dots, b_{t+1}, G)$ and explicit residual-shift condition $\Sigma_U((b_2, \dots, b_{t+1}); G) = d\mathbb{Z}/G\mathbb{Z}$ to Theorem 2.2(c) and the corresponding lower-bound step to its proof.
2. Replaced the positive-block spanning argument in the proof of Lemma 2.1 with a direct linear-functional annihilation proof.
3. Tightened the $a_E$-interval width lower bound in the proof of Theorem 2.2 to $\min\{E, U_{\mathrm{pref}}/u_E, W/u_E, (U_{\mathrm{pref}} + E u_E - W)/u_E\} - O(1)$.
4. Clarified the third column header of Table 2 to distinguish $t_{\mathrm{glob}}$ (unlock rows) from thin-component count $t$ (trap rows).
5. Redrew Figure 1(a) and updated its caption to match the exact verifier benchmark values.
6. Explicitly defined $H^*_U(p, q)$ and $\Sigma_U((b_2, \dots, b_{t+1}); G)$ and clarified the separate metric counts reported by `verify_fullrange_2adic.py`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25546591

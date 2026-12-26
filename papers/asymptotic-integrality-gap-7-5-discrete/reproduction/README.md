# Asymptotic Integrality Gap of at Least 7/5 for Discrete-Time Joint Replenishment

**Status:** Preprint (Version 1.0.1)
**Date:** December 25, 2026
**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · www.b2agi.com · www.transoperability.com · www.transoperability.org · ORCID 0009-0007-6512-3326

## Overview

This repository accompanies the preprint presenting a proof strategy (with finite exact checks on small instances) for an asymptotic integrality gap lower bound of $7/5 = 1.4$ for the standard LP relaxation of the Discrete-Time Joint Replenishment Problem (JRPD) on a parametric tree family with $K_0 = D/(4M)$, $s = 8D^4$, and $M = D^s$, whose algebraic ratio exceeds the $4/3$ barrier of Hennebelle and Segev (`arXiv:2612.39243v1`) for every integer $D \ge 36$. The complete self-contained hand proof of the integer lower bound is deferred to a companion note; the LP upper bound, algebraic gap formula, and global upper bound $\Gamma(c) \le 7/5$ for all $c > 0$ are proved directly in the paper.

## Repository Structure

- `paper/main.tex` — LaTeX source of the manuscript (Version 1.0.1).
- `paper/main.pdf` — Compiled PDF.
- `verification/check_independent_jrpd.py` — Independent exact-arithmetic Python verifier (`C1`–`C7`, `RESULT PASS_ALL fails=0`).
- `verification/check_independent_jrpd.out` — Recorded stdout from `check_independent_jrpd.py`.
- `verification/verify_hennebelle_segev_2612_39243.py` — Companion exact Python verifier (60 checks, `--negative 1/2/3`).
- `verification/verify_hennebelle_segev_2612_39243_c99.c` — Companion C99 verifier.
- `verification/hennebelle_segev_2612_39243_jrp_gap.lean` — Lean 4 verification of arithmetic identities, finite `decide` cases ($D = 2,\dots,6$), and abstract induction-step lemmas (with geometric tree facts entered as explicit hypotheses).
- `verification/hennebelle_segev_2612_39243_jrp_gap.lean.out` — Recorded output from Lean 4 checking.
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Version history.
- `SHA256SUMS` — SHA-256 digests for all packaged files.

## Reproducing the Checks

```bash
python3 verification/check_independent_jrpd.py
python3 verification/verify_hennebelle_segev_2612_39243.py
python3 verification/verify_hennebelle_segev_2612_39243.py --negative 1
python3 verification/verify_hennebelle_segev_2612_39243.py --negative 2
python3 verification/verify_hennebelle_segev_2612_39243.py --negative 3
```

Expected final line for `check_independent_jrpd.py`: `RESULT PASS_ALL fails=0`.
Expected final line for `verify_hennebelle_segev_2612_39243.py`: `CHECKS=60/60 STATUS=PASS_ALL`.
Expected behavior for `--negative 1/2/3`: exit code `1`. Unknown CLI flags exit with code `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25618261
Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25618262

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626635

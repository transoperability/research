# On the Marcus–Spielman–Srivastava Mixed-Characteristic Conjecture: A Proof in Dimension 2 and Exact Counterexamples Beyond Xu–Xu

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, https://www.transoperability.com/ · https://www.transoperability.org/, ORCID 0009-0007-6512-3326)
Date: December 26, 2026
Version: 1.0.2

> **Version 1.0.1 correction note:** The asymptotic $j$-block gap formula (formerly Theorem 4 in v1.0.0) and its claims to recover Xu–Xu Theorem 1 and Eq. (13) are **retracted** in Version 1.0.1. Section 5 now records the retraction and provides the exact degree-$d$ Laguerre representation derived from Xu–Xu Eq. (5). Theorem 2 (piecewise monotonicity) now explicitly requires $N = \lfloor d/\varepsilon \rfloor \ge 1$ and completes the proof of simplicity and strict positivity of $g_\varepsilon''(x^*)$ and $f_\varepsilon'(x^*)$.

> **Note on supplementary files:** `verification/check_independent_mss.py` is the **sole authoritative checker** (exact rational arithmetic via `fractions.Fraction`, ~1 s, 7/7 mutations caught). `verification/verify_xu_xu_2612_40299.py`, `verification/verify_xu_xu_2612_40299_c99.c`, and `proof_files/mss_mixed_char_poly_lean4.lean` are non-authoritative supplementary files. The Lean 4 file encodes integer algebraic identities and `decide` certificates for `d=15, 16, 17` and the `d=71` irrational bracket; Lean 4 CLI is not installed in the build environment, so the Lean file was not re-compiled here.

## Contents
- `paper.pdf` — Compiled manuscript (PDF).
- `paper.tex` — LaTeX source.
- `verification/check_independent_mss.py` — Sole authoritative exact-rational checker (`11` new rational forward counterexamples + Xu–Xu `d=61, eps=2/3` reproduced + `1` reverse case `d=59, eps=2/3` + `4` irrational forward counterexamples + `120` complex `d=2` families + `M1..M7` negative controls).
- `verification/check_independent_mss.out` — Archived output of `check_independent_mss.py`.
- `verification/verify_xu_xu_2612_40299.py`, `verification/verify_xu_xu_2612_40299_c99.c` — Non-authoritative supplementary source scripts.
- `proof_files/mss_mixed_char_poly_lean4.lean` — Supplementary Lean 4 file (not re-compiled; vacuous lemma removed).
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Quick Verification
```bash
python3 -I -B verification/check_independent_mss.py
```

Concept DOI: https://doi.org/10.5281/zenodo.25622440 (previous v1.0.1: https://doi.org/10.5281/zenodo.25634577; v1.0.0: https://doi.org/10.5281/zenodo.25622441)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25646776

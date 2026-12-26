# Toward Minimum-Degree Constant 2 for 2-Connected Subgraphs of Every Order: A Proof Strategy with Machine-Checked Arithmetic (Version 1.0.2)

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY ([https://www.transoperability.com/](https://www.transoperability.com/), [https://www.transoperability.org/](https://www.transoperability.org/))  
**ORCID:** 0009-0007-6512-3326  
**Date:** December 26, 2026  
**Status:** Preprint

## Contents
- `paper/main.tex` — LaTeX source.
- `paper/main.pdf` — Compiled PDF manuscript.
- `scripts/check_independent_tianye.py` — Independent Python verifier (12/12 checks, `--mutate 1..5` exit 1): 10-vertex reordering example, 2,938,411 valid `(n, d)` pairs (`18 <= n <= 2500`), `r` vs. `r_max` depth bound, small-`n` scope, Kashima `t=2, 3`, and clique-plus-chain inductive-step instances (`n=266, d=41, r=30`).
- `scripts/tianye_2612_39670_arith.lean` — Pure `Init` Lean 4.35.0 formalization (16 theorems, 0 `sorry`, 0 imports) of the integer inequalities, Kashima identity `(d+2)^2 = 3n+1`, and 10-vertex bitmask check.
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Scope Notice
The graph-theoretic arguments of Theorems 1–3 in `paper/main.pdf` are currently **proof sketches** (base case, degree-4 seed, Case 1 insertion invariant, Case 2 exact-order filling with the corrected `n-2+|W|` constant, and general recursion-depth bound remain open). The constant `2` is a target supported by the arithmetic and finite instances, not yet an established theorem. The Lean 4 file certifies only the integer inequalities, the Kashima arithmetic identity, and the 10-vertex bitmask check. The Python script checks finite ranges and specific graph instances (`n=266` clique-plus-chain).

## Reproducing Checks
```bash
python3 -I -B scripts/check_independent_tianye.py
python3 -I -B -O scripts/check_independent_tianye.py
```

Concept DOI: https://doi.org/10.5281/zenodo.25618244
Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25628825

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25642606

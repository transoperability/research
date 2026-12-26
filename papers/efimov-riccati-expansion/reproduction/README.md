# Exact Higher-Order Leading-Logarithm Polynomials, Series Inversion, and Formal Pole Radius for the Three-Boson Efimov Threshold Expansion

Author: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.2

## Scope
Short technical note building on Z. Wang, *Logarithmic structure of the Efimov function and universal relations at the three-atom threshold*, arXiv:2612.35019v1 (2026), https://arxiv.org/abs/2612.35019.
Model scope: three identical bosons, zero-range interactions, regular matching, fixed three-body parameter, no loss to deep dimers; no experimental claim.

## Contents
- `main.pdf` / `main.tex`: Typeset short note and LaTeX source.
- `fig1_riccati_convergence.pdf`: Two-panel figure showing `|y(theta)|` vs. `R` and the Darboux ratio at `n = 1..12`.
- `efimov_riccati_replay.py`: Exact `Fraction` replay of printed quantities in arXiv:2612.35019v1 and `g_1..g_7`.
- `efimov_riccati_extensions.py`: Exact `Fraction` verification of `g_8`, tangent-number leading coefficients, boundary values, `v`-eliminated relations, interval brackets for `R`, Darboux ratio, `b_4`/`b_5`, and Catalan limit.
- `check_independent_efimov.py`: Independent checker from Eqs. (S37)-(S38), Table I, and Eqs. (12), (13a), (35)-(38c), (42), (58), (60), (64)-(66), with `--mutate 1|2|3`.
- `EfimovRiccati.lean`: Core Lean 4 file (`thm1`, `thm2`, `thm3a`, `thm3b`; docstring of `thm3b` aligned with proved conjunctions).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction Commands
Both `efimov_riccati_replay.py` and `efimov_riccati_extensions.py` are required to verify the full claim set.

```bash
python3 -I -B efimov_riccati_replay.py
python3 -I -B -O efimov_riccati_replay.py
python3 -I -B efimov_riccati_replay.py --negative

python3 -I -B efimov_riccati_extensions.py
python3 -I -B -O efimov_riccati_extensions.py
python3 -I -B efimov_riccati_extensions.py --negative

python3 -I -B check_independent_efimov.py
python3 -I -B check_independent_efimov.py --mutate 1
python3 -I -B check_independent_efimov.py --mutate 2
python3 -I -B check_independent_efimov.py --mutate 3
```

Concept DOI: https://doi.org/10.5281/zenodo.25586955
Previous versions: v1.0.1 (https://doi.org/10.5281/zenodo.25590839), v1.0.0 (https://doi.org/10.5281/zenodo.25586956)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25607260

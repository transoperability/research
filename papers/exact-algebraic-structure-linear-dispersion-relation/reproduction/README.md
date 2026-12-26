# Exact Algebraic Structure of the Linear Dispersion Relation in a Moist Shallow-Water Model of Convective Self-Aggregation

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.5  
**Date:** 2026-12-25  
**Concept DOI:** `10.5281/zenodo.25580788` · **Previous versions:** `1.0.4` (`10.5281/zenodo.25607203`), `1.0.3` (`10.5281/zenodo.25587563`), `1.0.2` (unpublished internal review draft, superseded by `1.0.3`), `1.0.1` (`10.5281/zenodo.25585350`), `1.0.0` (`10.5281/zenodo.25580789`)  
**License:** CC-BY-4.0  

## Overview

This package analyzes the exact algebraic structure of the linear dispersion relation Eq. (14) (cubic Eq. S19, Text S3) in Da Yang, *Spontaneous Convective Organization in a Moist Shallow Water Model: Linear Theory and Nonlinear Simulations* (`arXiv:2612.35762v1`, 2026). All results stay strictly inside the linear theory of that model; vapor buoyancy and rotation on an $f$-plane are not addressed.

## Contents

- `main.tex` / `main.pdf` — Manuscript source and compiled PDF.
- `figures/moist_sw_neutral_curve.pdf` — Illustrative neutral-curve and large-$w^2$ Hopf-boundary figure.
- `src/moist_shallow_water_exact_checks.py` — 16 exact rational verification gates (`--negative` exits 1).
- `src/moist_shallow_water_replay_checks.py` — 8 independent exact replay checks (`--negative` exits 1).
- `src/check_independent_moist_shallow_water.py` — Independent randomized exact rational checker (`--mutate 1|2|3` exits 1; out-of-range `--mutate` exits 2).
- `src/verify_moist_sw.c` — Standalone 128-bit integer C99 verifier (5/5 checks).
- `src/MoistShallowWaterLinear.lean` — Core Lean 4 formalization over `Int` (10 theorems, zero Mathlib).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -B src/moist_shallow_water_exact_checks.py
python3 -I -B -O src/moist_shallow_water_exact_checks.py
python3 -I -B src/moist_shallow_water_replay_checks.py
python3 -I -B src/check_independent_moist_shallow_water.py
gcc -std=c99 -O2 -Wall -Wextra -Werror src/verify_moist_sw.c -o verify_moist_sw && ./verify_moist_sw
lean src/MoistShallowWaterLinear.lean
pdflatex main.tex && pdflatex main.tex && pdflatex main.tex
```

*Note:* The Lean 4 CLI is not installed in the packaging environment, so `lean src/MoistShallowWaterLinear.lean` was not executed during this revision; the file is included verbatim (zero `sorry`, zero Mathlib).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617396

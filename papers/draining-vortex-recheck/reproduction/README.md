# A Certified Re-Check of the Admissibility Boundary and Curvature Invariant in Nazari (2026)

Version: `1.0.3` (December 26, 2026)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, `www.transoperability.com` · `www.transoperability.org`, ORCID `0009-0007-6512-3326`)
Concept DOI: https://doi.org/10.5281/zenodo.25617818
Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25634894

## Overview

Short certified re-check of the algebraic relations governing the transcritical
draining-vortex solutions of the 2D nonlinear shallow water equations in
B. Nazari, *A family of transcritical exact solutions for the 2D nonlinear
shallow water equations: draining vortex inspired by a black hole*,
`arXiv:2612.29918v1` (18 Dec 2026, 12 pp.; primary `physics.flu-dyn`;
cross-lists `math-ph`, `math.AP`, `nlin.SI`). Companion repository cited in
the paper: https://github.com/B-Nazari/transcritical-exact-2D-SWE

This note does not address the paper's open item (p. 11): *"A survey of
stability across the admissible region remains to be done."*

## Contents

- `paper/paper.pdf` — typeset PDF (also distributed standalone).
- `paper/paper.tex` — LaTeX source.
- `verification/check_independent_draining_vortex.py` — independent exact
  `Fraction`/polynomial checker (`8/8 PASS`; `--mutate 1..5` all rejected with
  exit code 1; invalid `--mutate` IDs rejected with exit code 2).
- `verification/draining_vortex_verifier.py` — companion exact verifier
  (note: its Eq. (10) reduction is a 20-point grid; its curvature check uses
  units `g = 1`; excluding checks 4, 12, 15, and 16 leaves 12 substantive rows,
  or 11 if check 14 is also excluded).
- `verification/DrainingVortexAlgebra.lean` — pure `Init` Lean 4 file covering
  integer polynomial identities and literal arithmetic only (no Mathlib, no
  `sorry`, no `native_decide`; link to PDE equations is outside Lean).
- `verification/*.out` — reference outputs.
- `CHANGELOG.md` — summary of revisions across v1.0.0–v1.0.3.
- `RUN_RECORD.md` — build and dual-mode execution summary.
- `CITATION.cff` — machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Reproducing the Checks

```sh
python3 -I -S -B -W error verification/check_independent_draining_vortex.py
python3 -I -S -B -O -W error verification/check_independent_draining_vortex.py
for m in 1 2 3 4 5; do
  python3 -I -S -B -W error verification/check_independent_draining_vortex.py --mutate "$m"
done
python3 -I -S -B -W error verification/check_independent_draining_vortex.py --mutate 9
python3 -I -S -B -W error verification/draining_vortex_verifier.py
```

## Acknowledgments

The note author thanks B. Nazari for making `arXiv:2612.29918v1` and its
companion repository publicly available.

**Use of AI tools.** AI tools were used to write code, run computations, search
the literature and edit the text. The author checked the results and is
responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639484

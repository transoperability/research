# An Independent Certified Re-Check of Beam Stiffness Constants in Bowen et al. (2026)

Version: `1.0.2` (December 26, 2026)
Author: Henry Chan Jung / B2AGI · TRANSOPERABILITY / b2agi.com · www.transoperability.com · www.transoperability.org / ORCID 0009-0007-6512-3326
Concept DOI: `10.5281/zenodo.25616728`
Previous version (1.0.1): `10.5281/zenodo.25644273`
Earlier version (1.0.0): `10.5281/zenodo.25616729`

## Overview

This repository accompanies a short technical note providing an independent,
exact rational and Taylor-interval re-check of the Euler–Bernoulli beam
stiffness constants, asymptotic series coefficients, and two-mode optimization
ratios printed in the supplement of Bowen, Arora, Bawden, Carey, and Meng,
*Absolute thermodynamic limit to force sensing* (`arXiv:2612.34069v1`, 2026).

## Contents

- `paper/paper.tex` — LaTeX source for the short note
- `paper/paper.pdf` — Compiled PDF (6 pp. US Letter)
- `verification/check_independent_beam_closures.py` — Pure stdlib Python
  interval checker (`T1`–`T7`, plus `--mutate 1..5`; unknown flags exit `2`)
- `verification/check_independent_beam_closures.out` — Reference output
- `verification/verify_beam_closures.py` — Pure stdlib Python eight-gate
  checker (`C00`–`C07`, `--negative` exits `1`; unknown flags exit `2`)
- `verification/verify_beam_closures.out` — Reference output
- `verification/BeamClosures.lean` — Pure `Init` Lean 4 file certifying
  integer coefficient identities and quartic endpoint propagation only (no
  `cos`/`cosh`, certifies no transcendental root)
- `CITATION.cff` — Citation metadata
- `CHANGELOG.md` — Version history
- `RUN_RECORD.md` — Verification commands and summary
- `SHA256SUMS` — SHA-256 checksums for every file in the package (folder-prefixed)

## Reproduction

```bash
python3 -I -S -B -W error verification/check_independent_beam_closures.py
python3 -O -I -S -B -W error verification/check_independent_beam_closures.py
for m in 1 2 3 4 5; do
  python3 -I -S -B -W error verification/check_independent_beam_closures.py --mutate "$m"
done

python3 -I -S -B -W error verification/verify_beam_closures.py
python3 -O -I -S -B -W error verification/verify_beam_closures.py
python3 -I -S -B -W error verification/verify_beam_closures.py --negative  # must exit 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25646813

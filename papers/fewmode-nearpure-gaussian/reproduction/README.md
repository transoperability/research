# fewmode-nearpure-gaussian-1.0.3

Companion reproduction package for:

**Exact Complex-Disk Reduction and Few-Mode Near-Pure Lower Bounds for Non-Adaptive Bosonic Gaussian State Learning: Closing n=4 Under O(epsilon) Impurity; n=2,3 Gaps Remaining Open**

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Website: https://www.transoperability.com/ · https://www.transoperability.org/

Concept DOI: https://doi.org/10.5281/zenodo.25584777
Previous release (v1.0.1): https://doi.org/10.5281/zenodo.25585054

## Contents

- `paper/main.tex`, `paper/main.pdf`, `paper/fig_sensitivity_tail.pdf`: manuscript source, compiled PDF, and 2-panel vector figure.
- `verification/verify_preskill_2612_18669.py`: pure-integer/rational Python verifier (`imports=['sys']`, zero floats, zero `assert`s).
- `verification/verify_preskill_2612_18669.c`: ISO C99 verifier matching the Python transcript byte-for-byte.
- `verification/check_independent_fewmode_gaussian.py`: independent `fractions.Fraction` checker plus floating-point homodyne sampling diagnostics.
- `lean/preskill_2612_18669_fewmode_nearpure.lean`: 17 integer-polynomial identities and constant certificates (does not formalize Woodbury, tails, integrals, or Le Cam; Lean 4 binary was absent in the packaging sandbox so replay was not re-executed).
- `CHANGELOG.md`: revision history.
- `CITATION.cff`: citation metadata.
- `SHA256SUMS`: SHA-256 checksums for all package files.

## Reproduction

```bash
python3 -I -S -B -W error verification/verify_preskill_2612_18669.py
python3 -O -W error verification/verify_preskill_2612_18669.py
cc -std=c99 -O3 -Wall -Wextra -Werror verification/verify_preskill_2612_18669.c -lm -o /tmp/verify_c
/tmp/verify_c
python3 -I -S -B -W error verification/check_independent_fewmode_gaussian.py
sha256sum -c SHA256SUMS
```

Expected shared transcript: `TOTAL=200 FNV1A_64=85ae589f6eab8469`.
Expected independent checker: `CHECKS=1990 FAILS=0 MUTATION=0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25606256

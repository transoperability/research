# Exact 2x2 Dichotomy and a 3-Tier Lower Bound for the Money-Burning Ratio in Independent Bilateral Trade

Version: 1.0.1 (December 2026)
Author: Henry Chan Jung / B2AGI · TRANSOPERABILITY / www.transoperability.com · www.transoperability.org / ORCID 0009-0007-6512-3326
License: CC BY 4.0 (see LICENSE)
Concept DOI: https://doi.org/10.5281/zenodo.25614855
Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25614856

## Contents
- `paper.tex` / `paper.pdf`: Manuscript source and compiled A4 PDF (v1.0.1).
- `verify_babaioff_nisan_shaulker_2611_05505.py`: Stdlib-only exact integer verifier (`--negative 1|2|3` must exit 1; 6,655 AM-GM grid checks, 92 2x2 grid checks, 253 3x3 grid checks, digest `c114c375396c53d1`).
- `verify_babaioff_nisan_shaulker_2611_05505.c`: Integer-arithmetic C99 verifier matching the Python digest `c114c375396c53d1`.
- `check_independent_money_burning.py`: Independent exact checker (`--mutate 1|2|3` must exit 1).
- `BABAIOFF_NISAN_SHAULKER_2611_05505_THEOREMS.lean`: Core Lean 4 theorem file (no imports, 12 theorems, no `sorry`; header declares axioms `propext`, `Quot.sound`, and `Classical.choice`; not re-compiled in the packaging environment; checks integer inequalities on hand-typed closed-form utilities and compares three posted prices for the finite 3x3 witness).
- `CITATION.cff`: Citation metadata.
- `LICENSE`: CC BY 4.0 license text.
- `SHA256SUMS`: SHA-256 checksums for all package files.

## Reproduction
```bash
python3 -I -S -B -W error verify_babaioff_nisan_shaulker_2611_05505.py
python3 -I -S -B -W error -O verify_babaioff_nisan_shaulker_2611_05505.py
python3 -I -S -B -W error check_independent_money_burning.py
cc -std=gnu99 -O2 -Wall -Wextra -o verify_lm64 verify_babaioff_nisan_shaulker_2611_05505.c -lm && ./verify_lm64
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626416

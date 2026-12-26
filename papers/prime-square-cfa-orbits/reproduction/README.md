# Prime-Square Circular Florentine Arrays: Orbit Obstructions and Sharpness

Version 1.0.0 (December 25, 2026)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- Websites: https://www.transoperability.com · https://www.transoperability.org
- ORCID: https://orcid.org/0009-0007-6512-3326

## Contents

- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/main.pdf` — Compiled 6-page A4 PDF (533,761 bytes).
- `verification/verify_wu_wang_zha_2612_41127.py` — Standard-library Python verifier (no file I/O).
- `verification/verify_wu_wang_zha_2612_41127_c99.c` — ISO C99 verifier matching the Python stdout byte-for-byte.
- `verification/independent_check_florentine_orbits.py` — Separate brute-force orbit checker (no logarithm).
- `verification/independent_maxclique_hp_cfa.c` — Independent max-clique checker (no symmetry reduction beyond fixing Row 0).
- `verification/wu_wang_zha_2612_41127_florentine_orbit_obstructions.lean` — Pure-`Init` Lean 4 file covering the explicit arrays/matrices, the exhaustive `p = 3` search, elementary algebraic lemmas, and the Witt-carry identities for `p <= 23`. It does not formalize Theorem 1B in general, the WLOG reductions, or the exhaustive `p = 5` search.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS.txt`.

## Reproducing the Checks

```bash
python3 -I -S -B -W error verification/verify_wu_wang_zha_2612_41127.py
python3 -O -I -S -B -W error verification/verify_wu_wang_zha_2612_41127.py
python3 -I -S -B -W error verification/independent_check_florentine_orbits.py
gcc -std=c99 -O2 -Wall -Wextra -Werror verification/verify_wu_wang_zha_2612_41127_c99.c -o /tmp/verify_c99 && /tmp/verify_c99
gcc -O2 -Wall -Wextra verification/independent_maxclique_hp_cfa.c -o /tmp/maxclique && /tmp/maxclique 3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25630144

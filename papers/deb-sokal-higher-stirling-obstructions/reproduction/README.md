# Exact Obstructions for Higher-Order Stirling Cycle and Subset Triangles (v1.0.1)

Author: Henry Chan Jung  
Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)  
ORCID: https://orcid.org/0009-0007-6512-3326  
Date: December 24, 2026  
Status: Preprint, Version 1.0.1 (builds on v1.0.0, Zenodo DOI 10.5281/zenodo.25556548)

## Contents
- `paper/main.tex` — LaTeX source for the manuscript.
- `paper/main.pdf` — Compiled A4 PDF (also distributed standalone).
- `verification/` — Exact-rational Python 3 (stdlib-only) and ISO C99 (arbitrary-precision base-10^9, subrange cross-checks) verifiers:
  - `verify_base_obstructions.py` / `verify_base_obstructions.c`
  - `verify_hermite5_quartic_hankel.py` / `verify_hermite5_quartic_hankel.c`
  - `verify_cycle6_hurwitz_all_r.py` / `verify_cycle6_hurwitz_all_r.c`
- `proof_files/` — Pure-`Init` Lean 4 proof modules formalizing the core algebraic certificates (`HigherStirlingObstructions.lean`, `Hermite5QuarticHankel.lean`, `Cycle6HurwitzAllR.lean`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```sh
python3 -I -S -B -W error verification/verify_base_obstructions.py
python3 -I -S -B -W error verification/verify_hermite5_quartic_hankel.py
python3 -I -S -B -W error verification/verify_cycle6_hurwitz_all_r.py
gcc -std=c99 -O2 -Wall -Wextra -Werror verification/verify_base_obstructions.c -o /tmp/v1 && /tmp/v1
gcc -std=c99 -O2 -Wall -Wextra -Werror verification/verify_hermite5_quartic_hankel.c -o /tmp/v2 && /tmp/v2
gcc -std=c99 -O2 -Wall -Wextra -Werror verification/verify_cycle6_hurwitz_all_r.c -o /tmp/v3 && /tmp/v3
lean --version
lean proof_files/HigherStirlingObstructions.lean
lean proof_files/Hermite5QuarticHankel.lean
lean proof_files/Cycle6HurwitzAllR.lean
sha256sum -c SHA256SUMS
```

Previous release archive (v1.0.0): https://doi.org/10.5281/zenodo.25556548

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25580443

# Temporal Spanning Trees and Exploration in Nearly Temporally Acyclic Graphs

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, https://www.transoperability.com/ · https://www.transoperability.org/, ORCID 0009-0007-6512-3326)
Date: December 25, 2026
Version: 1.0.0

## Contents
- `paper.pdf` — Compiled manuscript (PDF).
- `paper.tex` — LaTeX source.
- `verification/verify_temporal_acyclic.py` — Pure Python 3 exact verifier (60 checks, FNV1A-64 lock).
- `verification/verify_temporal_acyclic.c` — Pure ISO C99 verifier matching Python output byte-for-byte.
- `verification/verify_temporal_acyclic.out` — Archived verifier output.
- `verification/check_independent_tst_texp.py` — Independent exhaustive small-case checker (TST, unicyclic, non-tree max lifetime, TEXP DP).
- `verification/check_independent_tst_texp.out` — Archived independent checker output.
- `verification/check_parent_csp.py` — Targeted n=6 unit test for the G[U] Tree-CSP parent-colour constraint (`--negative` exits 1).
- `proof_files/TemporalAcyclicFcn.lean` — Pure-Init Lean 4 file checking arithmetic identities and the 27-triple C_3 case (not re-compiled in sandbox without Lean CLI).
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Quick Verification
```bash
python3 -I -B verification/verify_temporal_acyclic.py
python3 -I -B -O verification/verify_temporal_acyclic.py
gcc -std=c99 -O2 -Wall -Wextra -o /tmp/vta verification/verify_temporal_acyclic.c && /tmp/vta
python3 -I -B verification/check_parent_csp.py
python3 -I -B verification/check_parent_csp.py --negative  # exits 1
python3 -I -B verification/check_independent_tst_texp.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25619886

# Isospectral equilateral quantum graphs on nine vertices

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea (`https://www.transoperability.com/`, `https://www.transoperability.org/`), ORCID `0009-0007-6512-3326`

## Contents

- `paper/main.pdf` — compiled manuscript (version `1.0.3`).
- `paper/main.tex` — LaTeX source.
- `raw/n9_groups.txt` — archived 316 nine-vertex spectral groups (644 graphs).
- `verification/verify_detT_and_length_assumptions.py` — standalone standard-library exact-arithmetic verifier for Propositions 1–3.
- `verification/check_n9_groups_v2.py` — standalone standard-library exact rational normalized-adjacency spectrum check across all 316 groups.
- `verification/replay_n9_recount_20261201.py` — standalone standard-library exact normalized-adjacency replay and optional local `--pistol-notebook` comparison.
- `verification/n9_review_scope_20261201.md` — preserved verification scope note from `1.0.2`.

Note: Historical macOS/Accelerate C++ scan prototypes (`scan_n9_full.cpp`, `bench_n9_sv.cpp`, `test_n8_gen.cpp`, `test_n9_gen.cpp`) and the superseded `check_n9_groups.py` remain archived in the published base Zenodo record (`doi:10.5281/zenodo.24983111`, v1.0.2); this replay bundle ships only portable, standard-library, argument-free, read-only exact Python verifiers.

## Replay

Run from this folder:

- `sha256sum -c SHA256SUMS`
- `python3 -I -S -B verification/verify_detT_and_length_assumptions.py`
- `python3 -I -S -B -O verification/verify_detT_and_length_assumptions.py`
- `python3 -I -S -B verification/check_n9_groups_v2.py`
- `python3 -I -S -B -O verification/check_n9_groups_v2.py`
- `python3 -I -S -B verification/replay_n9_recount_20261201.py`
- `python3 -I -S -B -O verification/replay_n9_recount_20261201.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25395047

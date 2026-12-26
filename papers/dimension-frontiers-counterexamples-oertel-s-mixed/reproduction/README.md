# Dimension Frontiers for Counterexamples to Oertel's Mixed-Integer Centerpoint Conjecture

Version: 1.0.4 (December 25, 2026)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: https://doi.org/10.5281/zenodo.25578004
Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25578005

## Contents
- `paper/main.pdf` and `paper/main.tex` — full manuscript with convex-body realization lemma, exact proofs, tables, and open questions.
- `scripts/verify_oertel_sharp_dimensions.py` — pure-integer Python 3 verifier (dual-mode `-I -B` and `-I -B -O`).
- `scripts/verify_oertel_sharp_dimensions_c99.c` — standalone integer-only ISO C99 verifier matching Python stdout byte-for-byte (`TOTAL_FNV1A_64=1e77374980bd1c79`).
- `scripts/check_geometry_independent.py` — independent rational polygon-clipping checker for skewed-cut fractions, `(16,4)` witness, weighted `m=162`, strict tail cuts, and all 8 certificate rows (exits nonzero on failure).
- `lean/oertel_sharp_dimensions_proof.lean` — Lean 4.35.0 formalization of arithmetic identities only (not the convex-hull geometry; not re-compiled in this environment because Lean is not installed here).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducing Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B scripts/verify_oertel_sharp_dimensions.py
python3 -I -B -O scripts/verify_oertel_sharp_dimensions.py
cc -O2 -Wall -Wextra -o /tmp/verify_oertel scripts/verify_oertel_sharp_dimensions_c99.c && /tmp/verify_oertel
python3 -I -B scripts/check_geometry_independent.py
```
Expected verifier checksum: `TOTAL_FNV1A_64=1e77374980bd1c79` and `STATUS=PASS_ALL`.
Built-in negative controls `--negative 1`, `--negative 2`, and `--negative 3` all exit with status `1`.

## Scope Note
- Extends the `(12, 5)` counterexample (`weak-oertel-conjecture` repository accompanying `arXiv:2612.36253v1`) to every `d >= 6` at `n = 12`.
- Proves `d = 4` for all `n >= 16` via the `13:7:1` rational polytope witness at `(16, 4)` (`m' = 1770`, surplus `+57`).
- Proves `d <= 3` is impossible only for the balanced three-skewed-cut simplex-fibre construction; Oertel's conjecture at `d <= 3` remains open.
- Proves low-`n` refutations of `2^-n/e` for `(12, d >= 107127)` and `(13, d >= 99060)` (sufficient-condition thresholds).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617210

# Condorcet dimension at most three under fourteen candidate symmetries

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326  
Institutional websites: https://www.transoperability.com/ · https://www.transoperability.org/  
Zenodo record: https://doi.org/10.5281/zenodo.24978018 (base published version 1.0.1; candidate revision 1.0.2)  
Keywords: Condorcet dimension, ranked elections, permutation groups, Farkas certificates, two-seat committees, B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents

- `paper/main.pdf` — compiled manuscript (version 1.0.2).
- `paper/main.tex` — LaTeX source.
- `certificates/condorcet_weights.json` — integer-weight certificates for `2 x Z_4` (three seats, bound `3/8`).
- `certificates/farkas_certs.json` — rational Farkas prefix certificates for the thirteen actions.
- `verification/generate_certs.py` — baseline certificate generator.
- `verification/verify_condorcet_certs.py` — exact rational verifier for Theorem 1 (stdlib-only).
- `verification/replay_condorcet.py` — exact integer-weight verifier for Theorem 2.
- `verification/verify_two_seat_fourcycles.py` — exact integer verifier for Theorem 3, Example 2, and the pair/triple separation of Example 1 (stdlib-only, zero floats, zero asserts, zero true division, zero dynamic evaluation).
- `witnesses/condorcet_3_8_SHA256SUMS` — baseline checksums for the `3/8` replay files.
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Replay

Run from this folder:

1. Integrity check:
   - `sha256sum -c SHA256SUMS`
2. Theorem 1 (thirteen actions):
   - `d=$(mktemp -d) && cp verification/verify_condorcet_certs.py certificates/farkas_certs.json "$d/" && python3 -I -B "$d/verify_condorcet_certs.py"`
   - `d=$(mktemp -d) && cp verification/verify_condorcet_certs.py certificates/farkas_certs.json "$d/" && python3 -I -B -O "$d/verify_condorcet_certs.py"`
3. Theorem 2 (`2 x Z_4`, three seats, sharp `3/8`):
   - `d=$(mktemp -d) && cp verification/replay_condorcet.py certificates/condorcet_weights.json "$d/" && python3 -B "$d/replay_condorcet.py"`
   - `d=$(mktemp -d) && cp verification/replay_condorcet.py certificates/condorcet_weights.json "$d/" && python3 -B -O "$d/replay_condorcet.py"`
4. Theorem 3 and Example 2 (`2 x Z_4`, two seats, sharp `1/2` and Condorcet dimension 3):
   - `python3 -I -B verification/verify_two_seat_fourcycles.py`
   - `python3 -I -B -O verification/verify_two_seat_fourcycles.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25533611

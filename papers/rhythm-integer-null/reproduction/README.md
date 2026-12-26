# A sharp 6/5 lower bound for the 1:1 rhythm-ratio bin quotient

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (Version 1.0.3).
- `proof_files/RhythmRatioNull.lean`
- `proof_files/mapping_musica_rhythm.md`
- `proof_files/musica_rhythm_proof.md`
- `verification/verify_musica_rhythm_v1.py`
- `verification/verify_overlapping_pairs_exact.py`
- `witnesses/musica_rhythm_witnesses.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_overlapping_pairs_exact.py`
- `python3 -I verification/verify_musica_rhythm_v1.py`
- `lean proof_files/RhythmRatioNull.lean && echo LEAN_OK`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25233129

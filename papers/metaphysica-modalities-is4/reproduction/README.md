# Exact modality counts for CS4, IS4, and crisp GS4

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326  
Version: 1.0.4 (December 2026) · Previous version: `doi:10.5281/zenodo.25551271` (v1.0.3) · Concept DOI: `doi:10.5281/zenodo.24704836`

Post-release review update of version 1.0.3. Requires Python >= 3.9 (standard library only; no third-party solver packages required for replay).

- `paper/main.pdf` — the paper (version 1.0.4, December 2026).
- `paper/main.tex` — LaTeX source.
- `CITATION.cff` — citation metadata (version 1.0.4, concept DOI `10.5281/zenodo.24704836`).
- `CHANGELOG.md` — release changelog.
- `RUN_RECORD.md` — clean-room replay record.
- `SHA256SUMS.txt` — SHA-256 manifest for all archived files (excluding itself).
- `certificates/meta_lean_cert.log` — recorded Lean 4 certificate check log.
- `raw/meta_solver.log` — archived exploratory solver log.
- `verification/MetaphysicaModalities.lean` — Lean 4 semantic coverage (`*_upper_*`) and finite-model separation (`*_lower_*`) checks (7, 31, 24, 35).
- `verification/check_meta_witnesses_v3.py` — active finite-model witness checker (exact Pacheco Definition 3 semantics).
- `verification/check_lemma15_counterexample.py` — two-world Lemma 15 witness checker.
- `verification/verify_first_split_cs4_is4_gs4c.py` — Proposition 2 lower-bound and witness verifier (general and infallible CS4, IS4, crisp GS4; supports `--negative` exiting 2).
- `verification/mapping_metaphysica_v3.md` — active correspondence table.
- `verification/check_meta_witnesses.py`, `verification/check_meta_witnesses_v2.py` — archived historical checkers superseded by `check_meta_witnesses_v3.py`.
- `verification/mapping_metaphysica.md`, `verification/mapping_metaphysica_v2.md` — archived historical correspondence tables superseded by `mapping_metaphysica_v3.md`.
- `witnesses/lemma15_counterexample.json` — Lemma 15 two-world witness data.
- `witnesses/meta_witnesses.json` — separating finite-model witness data.

Note: External historical records referenced in Appendix A (`inputs/PREDICTIONS_SEALED_20261127.md`, `inputs/2609.00736v1.txt`, and the standalone Lean `C3` source) are not bundled in this reproduction archive.

## Replay

Run from this folder (all active Python checks produce byte-identical stdout and empty stderr under `-I -S -B -W error` and `-O -I -S -B -W error`):

- `sha256sum -c SHA256SUMS.txt`
- `python3 -I -S -B -W error verification/check_meta_witnesses_v3.py`
- `python3 -I -S -B -W error verification/check_lemma15_counterexample.py`
- `python3 -I -S -B -W error verification/verify_first_split_cs4_is4_gs4c.py`
- `python3 -O -I -S -B -W error verification/verify_first_split_cs4_is4_gs4c.py`
- `python3 -I -S -B -W error verification/verify_first_split_cs4_is4_gs4c.py --negative` (expected exit code `2`)
- `lean verification/MetaphysicaModalities.lean`

Concept DOI (all versions): https://doi.org/10.5281/zenodo.24704836

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648855

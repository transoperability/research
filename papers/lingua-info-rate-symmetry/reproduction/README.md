# Word-boundary conditioning and dispersion in speech information rates

Revision archive for `1.0.2` (building on published Zenodo record `1.0.1`, [doi:10.5281/zenodo.24981051](https://doi.org/10.5281/zenodo.24981051)).

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))
- **Institutional URLs:** [https://www.transoperability.com/](https://www.transoperability.com/) · [https://www.transoperability.org/](https://www.transoperability.org/)
- **Keywords:** speech information rate, conditional entropy, word boundaries, coefficient of variation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents

- `paper/main.tex` and `paper/main.pdf`: Manuscript source and compiled PDF (`15` pages).
- `inputs/InfoRateData.csv` and `inputs/InfoRateData_LICENSE.txt`: Pinned supplementary speech observations (`2,288` rows, 17 languages) preserved byte-identical from `1.0.1`.
- `inputs/PRESEAL.md` and `inputs/PRESEAL.sha256`: Archived pre-execution hypothesis record (`2026-12-02`) preserved byte-identical with its SHA-256 seal.
- `verification/LinguaInfoRateSymmetry.lean`: Preserved Lean 4.35.0 formalization from `1.0.1`.
- `verification/verify_lingua_ir.py`: Pure-stdlib verifier for baseline reproduction, corpus/recording splits, 17-language table consistency, 16-point sensitivity sweep, and 3 control checks.
- `verification/verify_boundary_reset_limits.py`: Pure-stdlib verifier for the four cyclic binary regimes (`01 10 01 10`, `01 01 01 01`, `00 01 11 10`, `0 1`), exhaustive 336-cycle two-letter-word bounds and sign-reversal audit, and empirical corpus-limit counts.
- `verification/replay_udhr.py`: Replay helper for the pinned NLTK UDHR archive (`udhr.zip`).
- `witnesses/lingua_ir_symmetry_results.json`: Numerical summary archive.
- `certificates/lingua_ir_proof.md`, `proof_files/mapping_lingua_ir.md`, `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Replay

Run from the archive root:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_lingua_ir.py
python3 -I -B -O verification/verify_lingua_ir.py
python3 -I -B verification/verify_boundary_reset_limits.py
python3 -I -B -O verification/verify_boundary_reset_limits.py
python3 -I -B verification/replay_udhr.py
python3 -I -B -O verification/replay_udhr.py
```

In environments with Lean 4.35.0 installed or with the pinned `udhr.zip` downloaded locally:

```bash
lean -DwarningAsError=true verification/LinguaInfoRateSymmetry.lean
python3 -I -B verification/verify_lingua_ir.py --udhr-zip udhr.zip
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25421432

# Word-boundary conditioning and dispersion in speech information rates

Revision archive for `1.0.4` (building on published Zenodo record `1.0.3`, [doi:10.5281/zenodo.25867015](https://doi.org/10.5281/zenodo.25867015), prior `1.0.2`, [doi:10.5281/zenodo.25421432](https://doi.org/10.5281/zenodo.25421432), and Concept DOI [10.5281/zenodo.24730599](https://doi.org/10.5281/zenodo.24730599)).

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))
- **Institutional URLs:** [https://www.transoperability.com](https://www.transoperability.com) · [https://www.transoperability.org](https://www.transoperability.org)
- **Keywords:** speech information rate, conditional entropy, word boundaries, coefficient of variation, B2AGI, Transoperability, Theory of Transoperability, ToT
- **Title of record:** *Word-boundary conditioning and dispersion in speech information rates* (matching `paper/main.tex` and `CITATION.cff`; no Brown Corpus data appear anywhere in this manuscript or archive).

## Contents

- `paper/main.tex` and `paper/main.pdf`: Manuscript source and compiled PDF (`16` pages, A4).
- `inputs/InfoRateData.csv` and `inputs/InfoRateData_LICENSE.txt`: Pinned supplementary speech observations (`2,288` rows, 17 languages) preserved byte-identical from `1.0.1` and `1.0.2`.
- `inputs/PRESEAL.md` and `inputs/PRESEAL.sha256`: Archived pre-execution hypothesis record (`2026-12-02`) preserved byte-identical with its SHA-256 seal.
- `verification/LinguaInfoRateSymmetry.lean`: Preserved Lean 4.35.0 formalization from `1.0.1` and `1.0.2`.
- `verification/verify_lingua_ir.py`: Pure-stdlib verifier for baseline reproduction, equal-row / equal-language / equal-speaker corpus and recording splits, 17-language Lean table consistency, 16-point sensitivity sweep, 3 control checks, and `--negative` fail-closed mode.
- `verification/verify_boundary_reset_limits.py`: Pure-stdlib verifier for the four cyclic binary regimes (`01 10 01 10`, `01 01 01 01`, `00 01 11 10`, `0 1`), the `p_init = 1` lower-bound witness (`0 0 1 1`), exhaustive 336-cycle two-letter-word bounds and sign-reversal audit, empirical corpus-limit counts, and `--negative` fail-closed mode.
- `verification/replay_udhr.py`: Replay helper for the pinned NLTK UDHR archive (`udhr.zip`) and offline `self_check`.
- `witnesses/lingua_ir_symmetry_results.json`: Numerical summary archive.
- `certificates/lingua_ir_proof.md`, `proof_files/mapping_lingua_ir.md`, `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Replay

Run from the extracted top folder:

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_lingua_ir.py
python3 -I -S -B -O -W error verification/verify_lingua_ir.py
python3 -I -S -B -W error verification/verify_boundary_reset_limits.py
python3 -I -S -B -O -W error verification/verify_boundary_reset_limits.py
python3 -I -S -B -W error verification/replay_udhr.py
python3 -I -S -B -O -W error verification/replay_udhr.py
```

Negative-control checks (each exits with status `1`):

```bash
python3 -I -S -B verification/verify_lingua_ir.py --negative
python3 -I -S -B verification/verify_boundary_reset_limits.py --negative
```

In environments with Lean 4.35.0 installed or with the pinned `udhr.zip` downloaded locally:

```bash
lean -DwarningAsError=true verification/LinguaInfoRateSymmetry.lean
python3 -I -B verification/verify_lingua_ir.py --udhr-zip udhr.zip
```

## Build Parity

`paper/main.pdf` (`16` pages, A4, SHA-256 `1dd99b026aa65f53f56d4e96151726caa4f2b0697903c4f0de045fec4966999f`) is compiled deterministically from `paper/main.tex` with 3 passes of `pdflatex` (`SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, zero warnings, zero overfull boxes) and is byte-identical to the standalone release PDF.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25876624

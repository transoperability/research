# Run Record — c12-half-twist-rebound 1.0.3

- Date: 2026-12-25
- Version: 1.0.3 (revises v1.0.2, Concept DOI 10.5281/zenodo.25509341)
- Witness archive: `witnesses/c12_asymptotic_1e7_witnesses.json` (unchanged, SHA-256 `a9fcd5af0816ffe669ab14b596dfe939bf9f25b6763d5429addadc1a03602455`)
- PDF: `c12-half-twist-rebound-1.0.3.pdf` (3 pages, 398915 bytes, SHA-256 `46b8ad61a80c7493e6ea608e408bba07becc67bdaaf4a1eb7bedbc220e4e61b8`)

## Verification Commands & Outcomes
1. `python3 -I -S -B -W error evidence/verify.py`
   - Exit code: `0`, stderr: `0` bytes
   - Output: `AST_SELF_AUDIT=PASS viols=[]`, `WITNESS_SHA16=a9fcd5af0816ffe6`, `PROFILES {'untwisted': [4, 4, 4], 'half_twist': [4, 2, 2], 'point_inv': [0, 2, 1]}`, `TOTALS untwisted=12 half_twist=8 point_inv=3`, `NEGATIVE_CONTROLS=PASS`, `SHARPNESS=PASS`, `OVERALL=PASS`
2. `python3 -I -S -B -W error -O evidence/verify.py`
   - Exit code: `0`, stderr: `0` bytes, stdout byte-identical to normal mode (`diff -u` empty)
3. `python3 -I -S -B -W error evidence/verify.py --negative`
   - Exit code: `1`, stderr: `0` bytes
   - Output: `NEGATIVE_MUTATIONS sign_flip=CAUGHT mode_idx_shift=CAUGHT bracket_shift=CAUGHT caught=3/3`, `STATUS=REJECTED`
4. `python3 -I -S -B -W error evidence/verify.py --bogus`
   - Exit code: `2`, stderr: `Usage: verify.py [--negative]`

## Changes in 1.0.3
- Updated `evidence/verify.py` module docstring to describe exact strong-coupling lower-bound verification (removing legacy asymptotic text), added `--negative` mutation suite, and added strict CLI argument validation.
- Added complete Neumann-series and Weyl-inequality derivation of the scaled `LDL^T` residual inertia gates (`S = 2^110`) inside the proof of Theorem 1.
- Updated H19 bibliography entry to verified DOI `10.5281/zenodo.25615155` (concept `10.5281/zenodo.25615154`).
- Removed unminted DOI notice from page 1, `README.md`, and `CITATION.cff`, and removed duplicate running header text from page 1.
- Explicitly marked unarchived `1.5e7` / `10^8..10^10` checks and affine fit slope/intercept as unarchived numerical checks.
- Refined title and cleaned PDF metadata (`Author: Henry Chan Jung`, topical keywords).
- Updated house author block to include `www.transoperability.org`.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25624855
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

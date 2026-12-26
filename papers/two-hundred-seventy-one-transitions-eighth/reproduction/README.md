# Two Hundred Seventy-One Transitions (v1.0.1)

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: 10.5281/zenodo.25547288
Version 1.0.0 DOI: 10.5281/zenodo.25547289

## Contents
- `main.pdf`: 3-page A4 manuscript covering probe-certified jump transitions `o = 262..271` (`m = 6253..6471`).
- `main.tex`: LaTeX source (including closed-form definitions of `g_c`, `f_{b,c}`, `m_o`, `D_o`, macro-block partition, and `slope_tail(o)`).
- `fig1_h174.png`: 300 DPI two-panel figure (`L_res(o)` and exact tail slope minus `247/121`).
- `verify_h174.py`: Pure standard-library exact rational/integer probe verifier (no `float`, no `assert`, no `cmath`, no `__import__`, no file writes) with `--part 1..6`, `--checks-345`, and `--negative`.
- `CHANGELOG.md`: Summary of changes from v1.0.0 to v1.0.1.
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 checksums for all files in this directory.

## Reproducing the Verification
Run with isolated Python (`python3 -I -B`) using the 6-way split, fast exact arithmetic checks, or negative control:

```bash
python3 -I -B verify_h174.py --part 1
python3 -I -B verify_h174.py --part 2
python3 -I -B verify_h174.py --part 3
python3 -I -B verify_h174.py --part 4
python3 -I -B verify_h174.py --part 5
python3 -I -B verify_h174.py --part 6
python3 -I -B verify_h174.py --checks-345
python3 -I -B verify_h174.py --negative
```

Expected output tokens:
- `--part 1` (`slice=0:90`, 90 pairs + exhaustive `m=6` start boundary), `--part 2` (`slice=90:180`), `--part 3` (`slice=180:216`), `--part 4` (`slice=216:251`), `--part 5` (`slice=251:261`):
  - `[PASS] Thm1_transition_windows_exact (...)`
  - `[PASS] Thm1_next_gap_clear_and_start_boundary (...)`
  - `Summary: 2/2 checks passed (part N)` (exit 0)
- `--part 6` (`slice=261:271` plus Checks 3–5):
  - Same two tokens above, plus the three tokens of `--checks-345` below
  - `Summary: 5/5 checks passed (part 6)` (exit 0)
- `--checks-345`:
  - `[PASS] Thm1_272_plateau_offset_formula (plateaus=272, bad=0)`
  - `[PASS] Thm2_eighth_145_51blocks_and_tail_slope (...)`
  - `[PASS] Thm3_Lpre186_whiplash28_drop38_and_262_feedback (...)`
  - `Summary: 3/3 checks passed (checks-345)` (exit 0)
- `--negative` (mutates `TRANSITIONS[267]`, `o=268`):
  - `[NEGATIVE_CONTROL] Mutated TRANSITIONS[267] (o=268): ...`
  - `[FAIL] Thm1_272_plateau_offset_formula (len=271, bad=1)`
  - `[FAIL] Thm3_Lpre186_whiplash28_drop38_and_262_feedback`
  - `Summary: 1/3 checks passed (negative control; expected < 3, exiting 1)` (exit 1)

Concept archive: https://doi.org/10.5281/zenodo.25547288
Version 1.0.0 archive: https://doi.org/10.5281/zenodo.25547289

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612221

# Run Record (`1.0.4`)

- **Date:** 2027-01-01
- **Baseline:** Published Zenodo archive `1.0.3` (`doi:10.5281/zenodo.25867015`; prior `1.0.2` `doi:10.5281/zenodo.25421432`; prior `1.0.1` `doi:10.5281/zenodo.24981051`; Concept DOI `10.5281/zenodo.24730599`)
- **Candidate build engine:** `pdfTeX-1.40.24` (`SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`)
- **Candidate build scope:** Pre-deposit candidate build recorded below; downstream DOI-stamped release builds are recorded at deposit time.
- **Candidate PDF SHA-256 (`paper/main.pdf`):** `1dd99b026aa65f53f56d4e96151726caa4f2b0697903c4f0de045fec4966999f` (16 pages, A4)
- **Preserved byte-identical baseline files:**
  - `inputs/InfoRateData.csv` (`sha256: f4dde6def980ed4c461ad8fd666af64cbbaa967a2ac73702855fc70484c0732a`)
  - `inputs/PRESEAL.md` (`sha256: b4b9aecbbd1656f736a3f0bb8dc962c98e821191b64a8fd5462d1fedfe7982a7`, historical pre-execution commitment from `2026-12-02`)
  - `inputs/PRESEAL.sha256`
  - `verification/LinguaInfoRateSymmetry.lean` (`sha256: 9e9bf8d92b3af09346819ee880f87957eb1915d22a8f9a1a6c84c080b22fe0bf`)

## Commands Executed in `1.0.4`

Run from the extracted top folder:

1. `python3 -I -S -B -W error verification/verify_lingua_ir.py` and `python3 -I -S -B -O -W error verification/verify_lingua_ir.py`
   - Output (byte-identical): `VERIFIED_OK preseal=b4b9aecbbd16 rows=2288 r_ID_dW=-0.5097 fd_cv=0.1172->0.1277 rt_cv=0.1920->0.1273 dyadic=(0.0<0.5<1.0) lang_spk_cv=10/10 controls=3/3 table=17/17 sweep=16/16 udhr=summary`
   - Negative control (`--negative`): exit status `1` (`NEGATIVE_CONTROL_TRIGGERED: expected 2288 rows, got 2287`).
   - Unknown flag (`--bogus`): exit status `2`.
2. `python3 -I -S -B -W error verification/verify_boundary_reset_limits.py` and `python3 -I -S -B -O -W error verification/verify_boundary_reset_limits.py`
   - Output (byte-identical): `BOUNDARY_LIMITS_VERIFIED_OK cycles=336 regimes=(neg=254,zero=28,pos=54) balanced_min=-0.5000 pos2_diff=+0.1887 dict_rows=885/2288 udhr_neg=13/13`
   - Negative control (`--negative`): exit status `1` (`NEGATIVE_CONTROL_TRIGGERED: false bound H_w >= H_u violated on 01 10 01 10 (diff=-0.5000)`).
   - Unknown flag (`--bogus`): exit status `2`.
3. `python3 -I -S -B -W error verification/replay_udhr.py` and `python3 -I -S -B -O -W error verification/replay_udhr.py`
   - Output (byte-identical, 314 B): offline `self_check` JSON (`udhr_languages_configured=13`, `entropy_bounds_ok=true`, `witness_file_verified=lingua_ir_symmetry_results.json`).
   - Unknown flag (`--bogus`): exit status `2`.
4. `SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex` (3 passes, repeated across two clean build directories)
   - Deterministic PDF SHA-256 match (`1dd99b026aa65f53f56d4e96151726caa4f2b0697903c4f0de045fec4966999f`), `16` pages (A4), clean TeX log (`0` warnings, `0` overfull/underfull hboxes, `0` errors).
5. `sha256sum -c SHA256SUMS` (fresh unpack check)
   - All archived files verified `OK`.

## Honest Environment Scope Disclosure

- This `1.0.4` build ran in an offline Python 3 + TeX Live environment without a Lean 4 binary and without network access to re-download `udhr.zip`.
- Accordingly, `verification/LinguaInfoRateSymmetry.lean` is carried forward byte-identical from the `1.0.1` and `1.0.2` baselines (where Lean 4.35.0 verification was recorded), and `verify_lingua_ir.py` / `replay_udhr.py` were executed in offline summary / self-check mode against the pinned witness JSON rather than `--udhr-zip` source mode.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25876624
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 134644 bytes, SHA-256 1dd99b026aa65f53f56d4e96151726caa4f2b0697903c4f0de045fec4966999f. SHA256SUMS lists the deposited bytes.

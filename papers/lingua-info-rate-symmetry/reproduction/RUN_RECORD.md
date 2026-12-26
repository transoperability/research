# Run Record (`1.0.2`)

- **Date:** 2026-12-18
- **Baseline:** Published Zenodo archive `1.0.1` (`doi:10.5281/zenodo.24981051`)
- **PDF SHA-256 (`paper/main.pdf`):** `c5c52e07cb11f6c13fd89a26efb5dc8e2a52505d531c1265ff74b40052796b54` (16 pages)
- **Preserved byte-identical baseline files:**
  - `inputs/InfoRateData.csv` (`sha256: f4dde6def980ed4c461ad8fd666af64cbbaa967a2ac73702855fc70484c0732a`)
  - `inputs/PRESEAL.md` (`sha256: b4b9aecbbd1656f736a3f0bb8dc962c98e821191b64a8fd5462d1fedfe7982a7`, historical pre-execution commitment from `2026-12-02`)
  - `inputs/PRESEAL.sha256`
  - `verification/LinguaInfoRateSymmetry.lean`

## Commands Executed in `1.0.2`

1. `python3 -I -S -B verification/verify_lingua_ir.py` and `python3 -I -S -B -O verification/verify_lingua_ir.py`
   - Output (byte-identical, 172 B): `VERIFIED_OK preseal=b4b9aecbbd16 rows=2288 r_ID_dW=-0.5097 fd_cv=0.1172->0.1277 rt_cv=0.1920->0.1273 dyadic=(0.0<0.5<1.0) controls=3/3 table=17/17 sweep=16/16 udhr=summary`
2. `python3 -I -S -B verification/verify_boundary_reset_limits.py` and `python3 -I -S -B -O verification/verify_boundary_reset_limits.py`
   - Output (byte-identical, 145 B): `BOUNDARY_LIMITS_VERIFIED_OK cycles=336 regimes=(neg=254,zero=28,pos=54) balanced_min=-0.5000 pos2_diff=+0.1887 dict_rows=885/2288 udhr_neg=13/13`
3. `python3 -I -S -B verification/replay_udhr.py` and `python3 -I -S -B -O verification/replay_udhr.py`
   - Output (byte-identical, 314 B): offline `self_check` JSON (`udhr_languages_configured=13`, `entropy_bounds_ok=true`, `witness_file_verified=lingua_ir_symmetry_results.json`).
4. `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (3 passes)
   - Clean TeX log (`0` warnings, `0` overfull/underfull hboxes, `0` errors), `16` pages.
5. `sha256sum -c SHA256SUMS` (fresh unpack check)
   - All archived files verified `OK`.

## Honest Environment Scope Disclosure

- This `1.0.2` build ran in an offline Python 3 + TeX Live environment without a Lean 4 binary and without network access to re-download `udhr.zip`.
- Accordingly, `verification/LinguaInfoRateSymmetry.lean` is carried forward byte-identical from the `1.0.1` baseline (where Lean 4.35.0 verification was recorded), and `verify_lingua_ir.py` / `replay_udhr.py` were executed in offline summary / self-check mode against the pinned witness JSON rather than `--udhr-zip` source mode.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25421432
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

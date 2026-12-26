# Deterministic Verification Record

- Package version: `1.0.1` (date: `2026-12-24`; post-release review of v1.0.0 `doi:10.5281/zenodo.25583625`, Concept DOI `10.5281/zenodo.25583624`)
- Paper PDF: `paper/main.pdf` (9 pages A4, 388213 bytes; `pdflatex` 2 passes, 0 warnings, 0 overfull boxes)
- Header token-count gate (before `Abstract`, excluding `Keywords:`, allowing ORCID): `GATE=PASS` (`-rc`: 0)
- `scripts/verify_logrice_thresholds_a.py` (`-I -B` vs `-I -B -O`): `PY_DUAL_OK`, `CLAIM_GATES=16/16`, `OVERALL_STATUS=PASS`, script SHA-256 `02b8c3c071d6aa11232d611f6f4e2b22e6e49d979155677357ff7838db5d81fd`, stdout SHA-256 `f7011c39d1c9fe842cfd99623135848073ff47d2ee0b3f18c4c667c7d0389415`
- `scripts/verify_logrice_thresholds_b.py` (`-I -B` vs `-I -B -O`): `PY_DUAL_OK`, `SUMMARY: 8/8 ALL_PASS`, `CANONICAL_DIGEST: 588d928b44925f76884eebcb23ca32cb865c7b712241f4726107c16ccbbb5d27`, script SHA-256 `ce66a963586eb3052ff99155b0eb3a9b80162af81d2bc4dcfc3032978d36d6f2`, stdout SHA-256 `b33255a09b31cd96c830993758ea50759173225330e801a49482341332ca9888`
- `scripts/check_independent_logrice.py` (`-I -B` vs `-I -B -O`): `PY_DUAL_OK`, `SUMMARY ALL_PASS mutate=0` (13/13 checks: A1–A3 and B1–B10, plus 2 INFO lines), script SHA-256 `0f85ab3d0e7d6a23479d1abc5343d3a11f308447a5416bcfa328dfe5b4c2a645`, stdout SHA-256 `3448191dc42bc125c1a75798d559eca0737b8eedea53266142dc0001894d5c51`
- Negative and mutation controls: 13/13 exited with code `1` (`--negative` and `--mutate 1..4` on A and B; `--mutate 1..3` on independent checker).
- Lean file (`lean/LogRiceGrating.lean`): integer polynomial identities and inequalities only (no analytic `ln` bounds, monotonicity of `F`, or `C_6 < F < C_5`); not re-executed because Lean is unavailable in this environment.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25610829
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

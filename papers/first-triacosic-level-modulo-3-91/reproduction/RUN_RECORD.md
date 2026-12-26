# Verification Run Record (v1.0.1)

- **Date:** 2026-12-22
- **Scope:** Post-release delta wording fix in Theorem 1 (and Abstract alignment) clarifying truncation vs. single-term omission (`m <= 29`, `m <= 28`, `m <= 27`) to match the verifier's `build_d(m_max)` checks exactly. Verifier code unchanged.
- **Verifier:** `verification/verify_mod26183890704263137277674192438430182020124347_triacosic.py` (unchanged)
- **Dual-mode execution:** `python3 -I -B` and `python3 -I -B -O` both exited with `rc=0`, `stderr=0B`, `DIFF=0B`.
- **Checks:** `PASSED=174 FAILED=0`
- **Stdout SHA-256:** `17fd9bbd17dccb5e2759aaf2988661027e336bce848a710bd860bd7c93135cde`
- **Typesetting:** 2-pass `pdflatex` (`paper/main.pdf`: 3 pages, 436,217 bytes, 0 errors, 0 overfull, 0 underfull)
- **Key outputs:**
  - `Q3_30_NONZERO=8 SPAN=[60,117] SPLIT=(8,0,0)`
  - `Q81_29_NONZERO=61 SPAN=[58,118] GAPS=0 SPLIT=(20,21,20) V3=(15,13,25,8)`
  - `Q2187_28_NONZERO=62 SPAN=[56,117] GAPS=0 SPLIT=(21,20,21) V3=(9,9,34,5,4,0,1)`
  - `TRUNC_OMIT30=42/120 SPAN=[60,119] SPLIT=(14,14,14)`
  - `B19_DEFECT_V3=94 UNIT=2`
- **Negative mutation tests:** `neg1`, `neg2`, `neg3` verified previously (verifier unchanged).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25544443
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

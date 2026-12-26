# Unbounded sign-representation density gaps beyond the Fourier support

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.4 (December 25, 2026)

## Contents

- `paper/main.pdf`, `paper/main.tex` — manuscript PDF and LaTeX source (post-release review revision)
- `verification/verify_repaired_bounds_v101.py` — exact integer-arithmetic verifier for the repaired v1.0.1 closed-form bounds (`M_{k,s}`, `M_3^r`, `L_2^r`) with negative controls (`--negative 1|2|3`)
- `verification/verify_sign_density_gap.py` — preserved v1.0.0 exact integer-arithmetic verifier (6 suites, stdlib only, Python 3.9+ compatible; checks base instance, explicit upper-bound margins, Fourier structure at `M_2`/`L_2`, and v1.0.0 arithmetic assuming the stronger pure-`z` count)
- `verification/verify_sign_density_gap.c` — preserved v1.0.0 C99 verifier matching Python stdout byte-for-byte
- `verification/check_independent_sign_density.py` — independent Fraction-based checker with `--sections` flag (e.g., `--sections A,B,C,D,E,G` to skip the slow brute-force LP in section `F`)
- `proof_files/SignDensityGap.lean` — Lean 4 core-only formalization of v1.0.0 integer arithmetic inequalities only (Boolean functions and Walsh–Hadamard transforms are not modeled in Lean)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS` — run record, changelog, citation metadata, and checksums

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_repaired_bounds_v101.py
python3 -I -B -O verification/verify_repaired_bounds_v101.py
python3 -I -B verification/verify_sign_density_gap.py
python3 -I -B -O verification/verify_sign_density_gap.py
cc -O2 -Wall -Wextra -o /tmp/verify_sign_density_gap verification/verify_sign_density_gap.c
/tmp/verify_sign_density_gap
python3 -I -B verification/check_independent_sign_density.py --sections A,B,C,D,E,G
```

Expected digest for the preserved v1.0.0 Python and C99 runs: `TOTAL_FNV1A_64=5a6ae261c10ba173`.
Expected digest for `verify_repaired_bounds_v101.py`: `ca4a3ea7329fd6bda0783328f92c906d18ef8ef5b78798dfbdc9a0c53393e75e`.
Tamper tests (run each integer value separately):
- `python3 -I -B verification/verify_repaired_bounds_v101.py --negative {1,2,3}` (each exits with code 1)
- `python3 -I -B verification/verify_sign_density_gap.py --negative {1,2,3}` (each exits with code 1)

Concept DOI: https://doi.org/10.5281/zenodo.25575526
Previous version (v1.0.3): https://doi.org/10.5281/zenodo.25627049

## 1.0.4 Notes
- Compiled PDF: `paper/main.pdf` (11 pages Letter, 315,452 bytes).
- Zenodo metadata title check: ensure live title reads `(n >= 16)` (NOT `(n <= 16)`).
- Legacy v1.0.0 verifiers (`verify_sign_density_gap.py/.c` suites 5–6) and `proof_files/SignDensityGap.lean` (`thm09`–`thm11`) contain superseded pure-$z$ coefficients (`19k`, `5v-2`, `3v-2`, gap `2344`); **do not cite** those superseded numbers. Use `verification/verify_repaired_bounds_v101.py` (`--negative 1|2|3`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639087

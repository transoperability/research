# INTAKE-FLAG-06 (GB, 25327559) v1.0.2 Run Record
- Date: 2026-12-18 (KST)
- Base: v1.0.1-rc5 (prior review PASS)
- Upgrades in v1.0.2:
  - Strengthened Theorem 6 (`thm:all3x3`) to the exact corner bound `M(A) >= m^3 - 6m + beta(R,C)`.
  - Added Remark `rem:tiers`: 16-pattern GF(2)-rank characterization of `beta in {5,7,9}` (rank 2 -> 5 [6], rank 1 -> 7 [9], rank 0 -> 9 [1]), reproducing `{5:192, 7:288, 9:32}` without 512-matrix brute force; exact Gaussian binomial tier frequencies `m=16: (4096,6048,651)/10795` (verified by exact enumeration of all 10,795 2D subspaces of F_2^8) and `m=32: (65536,97920,10795)/174251`.
  - Added Remark `rem:aold4007`: for `S = {74,195,208}`, `beta(S,S) = 7` and explicit end-to-end witness certifies `M(A_old) >= 4007` (narrowing `[4005,4025]` to `[4007,4025]`), contrasting with the standard bent witness scoring `4001` (corner `1`).
  - Updated Open Questions Q2 (verified `m=32` bent witness `32581`, `R_1021 >= 504930`) and Q3 (`M(A_old) in [4007,4025]`).
  - Added standalone `Use of AI Tools` section before the bibliography.
- Verification:
  - `verify_intake_flag06.py`: unchanged from v1.0.1-rc5 (`INTAKE_FLAG_06_VERIFICATION_PASS`).
  - `verify_beta_refinement.py`: `python3 -I -B -W error` (RC=0, stderr=0 B) and `python3 -I -B -O -W error` (RC=0, stderr=0 B), byte-identical stdout (`BETA_REFINEMENT_VERIFICATION_PASS`).
- Build: 2-pass `pdflatex` (RC=0/0, 9 pages, 362,203 B, 0 errors, 0 overfull, 0 undefined).
- Zero-leak scan: clean across all archived text files.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25349039
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

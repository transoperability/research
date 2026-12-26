# Run record — version 1.0.5, 7 December 2026

Fresh unpack of `mathematica-berlekamp-r13-1.0.5.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 65/65 OK; the file set equals the list |
| C1 verification/verify_berlekamp_r13.py | PASS | 6.6 s | ALL CHECKS PASS (0 FAIL, elapsed=6.57s) -> R_13 in [62, 65], R_16 in [100, 102], n=13..21 UPDATED |
| C9 verification/verify_berlekamp_v9.py | PASS | — | BERLEKAMP v9 positive control+NEGATIVE_CONTROL ALL PASS (0 FAIL) -> GLOBAL BOUND 314/46^1.5 = 1.00645161 |
| C9 verification/verify_berlekamp_v9_r2.py | PASS | — | BERLEKAMP v9 positive control+NEGATIVE_CONTROL ALL PASS (0 FAIL) -> GLOBAL BOUND 314/46^1.5 = 1.00645161 |
| C10 verification/verify_berlekamp_v10.py | PASS | 1.4 s | BERLEKAMP v10 positive control+NEGATIVE_CONTROL ALL PASS (0 FAIL) -> GLOBAL BOUND 433/57^1.5 = 1.00617984 (unique peak n=57 G<=433) |
| C11 verification/verify_r13_bound64.py | PASS | — | Witness reproduced: 8192 sign choices, max 45, R13>=62 |

## 1.0.4 record (5 December 2026)

Fresh unpack of `mathematica-berlekamp-r13-1.0.4.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 65/65 OK; the file set equals the list |
| C1 verification/verify_berlekamp_r13.py | PASS | 4.2 s | [THEOREM-5.2-IMPROVED] max_{13<=n<=21} G_n/n^1.5 = 1.007959 < sqrt(9/8) = 1.060660 (prev 75*sqrt(17)/289 = 1.070010) |
| C2 verification/verify_berlekamp_r13.py | PASS | 4.2 s | ALL CHECKS PASS (0 FAIL, elapsed=4.17s) -> R_13 in [62, 65], R_16 in [100, 102], n=13..21 UPDATED |
| C3 verification/BerlekampConstant_v4_r2.lean | PASS | 0.5 s | 'unified_193_33_bound' depends on axioms: [propext, Quot.sound] |
| C3 verification/verify_theorems_efg_r2.py | PASS | 0.1 s | THEOREMS EFG positive control+NEGATIVE_CONTROL ALL PASS (0 FAIL) -> GLOBAL BOUND 193/33^1.5 = 1.018091 |
| C3 verification/paley_25_29.c | PASS | 1.6 s | PALEY32_29 R29>=343 G29<=155 |
| C5 verification/BerlekampConstant_v5.lean | PASS | 0.4 s | 'unified_531_65_bound' depends on axioms: [propext, Quot.sound] |
| C6 verification/BerlekampConstant_v6.lean | PASS | 0.5 s | 'unified_2215_2197_bound' depends on axioms: [propext, Quot.sound] |
| C7 verification/BerlekampConstant_v7_r2.lean | PASS | 0.6 s | 'unified_97_21_bound' depends on axioms: [propext, Quot.sound] |
| C8 verification/BerlekampConstant_v8.lean | PASS | 0.5 s | 'unified_1023_101_bound' depends on axioms: [propext, Quot.sound] |
| C9 verification/BerlekampConstant_v9.lean | PASS | 0.5 s | 'unified_314_46_bound' depends on axioms: [propext, Quot.sound] |
| C10 verification/BerlekampConstant_v10.lean | PASS | 0.5 s | 'unified_433_57_bound' depends on axioms: [propext, Quot.sound] |
| C10 verification/verify_berlekamp_v10.py | PASS | 1.4 s | BERLEKAMP v10 positive control+NEGATIVE_CONTROL ALL PASS (0 FAIL) -> GLOBAL BOUND 433/57^1.5 = 1.00617984 (unique peak n=57 G<=433) |
| C11 verification/verify_r13_bound64.py | PASS | 0.2 s | R13 upper certificate: pair=20097/512; quartet=5019/128; G13>=41; R13<=64 |
| C5 verification/verify_berlekamp_v5.py | PASS | reused | REUSED receipt 2026-12-05T09:38:24 (38 s not rerun): BERLEKAMP v5 positive control+NEGATIVE_CONTROL ALL PASS (0 FAIL) -> UNCONDITIO |
| C5 verification/verify_witnesses_26_33_37_41.c | PASS | reused | REUSED receipt 2026-12-05T09:41:22 (178 s not rerun): [EXACT n=41] Paley1-44 del(0,1,2): G_41 <= 259 (R_41 >= 711, |
| C6 verification/verify_berlekamp_v6.py | PASS | reused | REUSED receipt 2026-12-05T09:37:44 (72 s not rerun): BERLEKAMP v6 positive control+NEGATIVE_CONTROL ALL PASS (0 FAIL) -> GLOBAL BOU |
| C7 verification/verify_berlekamp_v7_r2.py | PASS | reused | REUSED receipt 2026-12-05T09:33:49 (117 s not rerun): BERLEKAMP v7 positive control+NEGATIVE_CONTROL ALL PASS (0 FAIL) -> SUB-1.008  |
| C8 verification/verify_berlekamp_v8.py | PASS | reused | REUSED receipt 2026-12-05T09:36:41 (169 s not rerun): BERLEKAMP v8 positive control+NEGATIVE_CONTROL ALL PASS (0 FAIL) -> GLOBAL BOU |
| C9 verification/verify_berlekamp_v9_r2.py | PASS | reused | REUSED receipt 2026-12-05T09:37:28 (47 s not rerun): BERLEKAMP v9 positive control+NEGATIVE_CONTROL ALL PASS (0 FAIL) -> GLOBAL BOU |
| tectonic main.tex | PASS |  | 0 warnings, 22 pages |

## 1.0.7 Packaging Verification (2026-12-15)

- Preserved `1.0.7` baseline ZIP SHA-256: `6f762e8e6773be97b78a9f6b11e3b201499e557e20e89d1552bf61da28d73643` (66/66 root manifest; `witnesses/SHA256SUMS` 3/3).
- Current `1.0.7` verification commands (run from unpacked `mathematica-berlekamp-r13-1.0.7/`):
  - `sha256sum -c SHA256SUMS` -> 67/67 OK (includes `witnesses/SHA256SUMS`, excludes root `SHA256SUMS`).
  - `(cd witnesses && sha256sum -c SHA256SUMS)` -> 3/3 OK.
  - `python3 -I -B verification/verify_stage_separation_v1.py` vs `python3 -I -B -O verification/verify_stage_separation_v1.py` -> 0-byte diff (`VERIFIED_STAGE_SEPARATION checks=13 fails=0 f13=45 r13_window=[62,64] mid_start=242 bottleneck_n=57`).

## 1.0.7 Determinism Repair Verification (2026-12-20)

- Preserved `1.0.7` PDF SHA-256: `622beaf0c3bae8fa3f5db22413ce0cbf3b88dce162dc353e8d2c278d801560b4` (byte-identical).
- Fix: `verification/census_r57.py` had zero Python `assert` statements (only the word `asserts` in the docstring); the sole source of output difference between `python3 -I` and `python3 -I -O` was wall-clock `elapsed_s={time.time()-t0:.2f}`. Removed `elapsed_s` and unused `time` import.
- Dual-mode replay (`python3 -I -B verification/census_r57.py` vs `python3 -I -B -O verification/census_r57.py`): 0-byte diff, exit code `0`.

## Release build

- Released version: 1.0.7, https://doi.org/10.5281/zenodo.25536714
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

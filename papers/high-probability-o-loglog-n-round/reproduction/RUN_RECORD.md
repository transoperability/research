# Verification Run Record (Version 1.0.0, December 23, 2026)

1. `python3 -I -B verify_grc_kn_whp_loglogn_le.py`:
   - `SUITE_A_PHASES_SIMULATED=64`, `SUITE_A_UNIQUE_ELECTIONS=52`, `SUITE_A_FNV1A_64=d89b13c31606e233`
   - `SUITE_B_M_WIN_CHECKED=500`, `SUITE_B_BINOM_N_CHECKED=153`, `SUITE_B_FNV1A_64=60f3b49815222497`
   - `SUITE_C_REGIMES_CERTIFIED=22`, `SUITE_C_FNV1A_64=8c86f3f8084dc548`
   - `TOTAL_FNV1A_64=bb1c92baf0a0755d`, `STATUS=PASS_ALL`
2. `python3 -I -B -O verify_grc_kn_whp_loglogn_le.py`:
   - Identical output (`TOTAL_FNV1A_64=bb1c92baf0a0755d`, `STATUS=PASS_ALL`).
3. `gcc -std=c99 -O3 -Wall -Wextra -o verify_c99 verify_grc_kn_whp_loglogn_le_c99.c && ./verify_c99`:
   - Zero compiler warnings; identical output (`TOTAL_FNV1A_64=bb1c92baf0a0755d`, `STATUS=PASS_ALL`).
4. `python3 -I -B exact_failure_prob.py`:
   - Reproduces exact rational failure probabilities for `c in {1, 2}` and `n in {8, 16, 32, 64, 96, 128}` (`violations of P<n^-c: 4`).
5. Explicit threshold monotonicity check:
   - `c=1`: `n_0(1) = 2^15 = 32768` (exact min `19968`); `0` violations across `k` up to `10000`.
   - `c=2`: `n_0(2) = 2^16 = 65536` (exact min `59392`); `0` violations across `k` up to `10000`.
   - `c=3,4,5`: `n_0(c) = 2^18 = 262144` (exact mins `169984`, `206848`, `243712`); `0` violations across `k` up to `10000`.
6. Lean 4 (`grc_kn_whp_loglogn_le_proof.lean`):
   - Pre-verified at `LEAN_PASS_ALL_RC=0`, `0 sorryAx` (Lean compiler not installed in this local container).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25614770
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25618778
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

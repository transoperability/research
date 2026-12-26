# RUN_RECORD — Version 1.0.1

- **Date (KST):** 2026-12-24
- **Concept DOI:** `10.5281/zenodo.25579294`
- **Previous Version:** `10.5281/zenodo.25579295` (v1.0.0)
- **Changes from v1.0.0:**
  - Added explicit normalized discrete Racah coefficients, involution identity, and Farkas dual criterion proof in Section 2.
  - Added explicit prior-art comparison with Xiang (Zenodo 25005424, 9 Dec 2026) in Abstract and Section 1.
  - Added explicit integer `alpha` coefficient table, `P_K` / `-Q_K` polynomial definitions, and Taylor upper bound in Section 3 (`8` subintervals per certificate, `24` total, `768` positive entries).
  - Scoped the hexagonal-lattice `A_2` barrier result to exact rational ordering `K < c_K < (2*sqrt(3)/pi)*K`.
  - Added all four explicit finite-`n` integer dual vectors `h` in Section 4 (clarifying equality with `K*(t+1)^2-1`).
  - Aligned Lean 4 comments (`proof_files/pi_quantum_delsarte_proof.lean`) and Python verifier comments (`verification/verify_pi_quantum_delsarte.py`) with single-length non-monotonicity caveats.
  - Added bibliography entries for Xiang (2026), Ouyang (2014), Pollatsek–Ruskai (2004), and Aydin–Alekseyev–Barg.

## Verification Outputs
- `python3 -I -S -B -W error verification/verify_pi_quantum_delsarte.py`: `TOTAL_FNV1A_64=88a1da0a0fed584d`, `STATUS=PASS_ALL`
- `python3 -I -S -B -O -W error verification/verify_pi_quantum_delsarte.py`: byte-identical stdout, `TOTAL_FNV1A_64=88a1da0a0fed584d`, `STATUS=PASS_ALL`
- `python3 -I -S -B -W error verification/verify_pi_quantum_delsarte.py --negative {1,2,3}`: exit code `1` on all 3
- `gcc -std=c99 -O2 -Wall -Wextra -Werror verification/verify_pi_quantum_delsarte_c99.c`: byte-identical stdout, `CROSS_LANG_XDIFF=0`, `TOTAL_FNV1A_64=88a1da0a0fed584d`, `STATUS=PASS_ALL`
- Note: `lean` compiler not present in this sandbox; `proof_files/pi_quantum_delsarte_proof.lean` had comment-only updates aligned to single-length caveats.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25607879
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

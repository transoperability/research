# Run Record — Mod-177147 Excess-5 Valuation Cascade (v1.0.4)

- Date: 2026-12-25
- Scope: Post-release review delta repair of v1.0.3 (`doi:10.5281/zenodo.25603522`): synced stdout SHA-256/title/dual website URLs, cited companion record (`10.5281/zenodo.25404958`) for `S_k in Z[1/2]`, clarified `q_k = T_k/54` and `v_3(T_11)=12`, fixed Figure 1 caption and Open Q1 formal quartic term, added `b_n` and `gamma` evaluator formulas, removed `0.059 s` timing claim, and upgraded verifier (`37/37`, strict CLI `--negative`/`--mutate 1|2|3` exit `1`, unknown args exit `2`).
- Verifier: `verification/verify_mod177147_exc5.py` (Python 3 stdlib: `fractions`, `sys`; zero floats/asserts/eval/exec/file writes)
- Normal mode (`python3 -I -S -B -W error`): exit 0, `CHECKS_PASSED: 37/37`, empty stderr
- Optimized mode (`python3 -I -S -B -O -W error`): exit 0, byte-identical (`DIFF=0`), empty stderr
- Stdout SHA-256: `bfc45764db06dd1574c0e37ef0187dad3535af50d925878758d011a52f1b6544`
- Mutation & CLI checks:
  - `--negative`: exit 1 (`FAIL: exact_T_mod177147_10`)
  - `--mutate 1`: exit 1 (`FAIL: exact_T_mod177147_10`)
  - `--mutate 2`: exit 1 (`FAIL: Q9_cube_mod9`)
  - `--mutate 3`: exit 1 (`FAIL: exc5_mod177147_s0_q19`)
  - `--bogus`: exit 2 (`usage: verify_mod177147_exc5.py [--negative | --mutate 1|2|3]`)
- Read-only negative controls printed on every replay:
  - `NEGATIVE_CONTROL_DROP_C9_MISMATCHES_0_119: 96`
  - `NEGATIVE_CONTROL_DROP_Q243_MISMATCHES_0_119: 116`
  - `NEGATIVE_CONTROL_ZERO_T10_MISMATCHES_0_119: 26`
  - `NEGATIVE_CONTROL_WRONG_D3_RULE_MISMATCHES_18: 4`

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25631516
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

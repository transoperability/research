# Verification for 1.0.6 · 24 December 2026

Updated after post-release review of v1.0.5 (`doi:10.5281/zenodo.25552011`) to:
1. Mark `proof_files/postselection_nesting_proof.md` header and Theorems 1--3 as `SKETCHED` (matching Appendix A.3 and `mapping_math_postselection.md`).
2. Fix Appendix A.2 file list from "five files" to "six files" by adding `verification/verify_constant_block_v1.py`.
3. Unify version/DOI metadata across `README.md`, `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, and `paper/main.tex` to `1.0.6` (previous version v1.0.5 `10.5281/zenodo.25552011`).
4. Add the divergence direction for $\delta \in [1/4, 1/2)$ and $W_j, w_j > 0$ positivity note in Theorem 2 (`thm:const-block`).
5. Clarify Lean's `budget_strictly_lt_one` scope in Appendix A.1.
6. Sharpen Example `ex:bias` upper-machine output-0 mass from $\varepsilon s$ to $\varepsilon(1-\varepsilon)^\ell = \varepsilon^2 s$ and $B_+$ accordingly.
7. Add "(corrected version)" to the Aaronson et al. reference.

Both Python verification scripts were replayed with `python3 -B` and produced identical output with exit code `0` and empty stderr. `SHA256SUMS` covers every file except itself.

### verify_postselection_v1.py

    VERIFIED_OK parity_cases=11 sec4_cases=3 slack_cases=3

### verify_constant_block_v1.py

    CONSTANT_BLOCK_T3_T4_VERIFIED: biases=8 supports=11
    COUNTEREXAMPLE_A51_100: T1_diverge(d=49/100) T2_sum=2533/264>1 T3_sum=294117/352936>5/8
    AST_AUDIT: PASS floats=0 asserts=0 divs=0 eval_exec=0

## Release build

- Released version: 1.0.6, https://doi.org/10.5281/zenodo.25602577
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

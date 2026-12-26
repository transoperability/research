# Verification Run Record

- Date: 2026-12-25
- Version: `1.0.1` (repair candidate for Zenodo `10.5281/zenodo.25540740`)
- Target modulus: `3^51 = 2153693963075557766310747`
- Defect modulus: `3^48 = 79766443076872509863361`
- Audit modulus: `3^53 = 19383245667680019896796723`
- Block size: `B = 3^11 = 177147`
- Verifier: `verification/verify_mod2153693963075557766310747_hexadecic.py`
- Standard mode (`python3 -I -B`): `passed=77 failed=0`, exit code `0`, stderr `0` B, stdout SHA-256 `10bc22f0803f053007a2c7ca1c05380c8b40b03b063d4d66f091a798e8f6b65a`
- Optimized mode (`python3 -I -B -O`): `passed=77 failed=0`, exit code `0`, stderr `0` B, `0`-byte diff vs. standard mode
- Negative controls (`--mutate 1`, `--mutate 2`, `--mutate 3`, `--negative`): `4/4` exited with code `1` (`passed=76 failed=1`)
- Invalid CLI checks (`--bogus`, `--mutate 99`, `--mutate x`): `3/3` exited with code `2` with usage message on stderr
- Additional checks added in `1.0.1`:
  - `T_div_27_all_k_2_to_119` (exact divisibility $27 \mid T_k$ for $2 \le k < 120$)
  - `B11_v3_B3e3_ge_53` ($v_3(S_1^3 - 3S_1 S_2 + 2S_3) = 22 \implies v_3(B^3 e_3) \ge 54$)
  - `u3_fact_qb1`, `u3_fact_qb2`, `u3_fact_qb3` (direct factorial vs. shifted evaluator at $n \in \{B+65, 2B+65, 3B+17\}$)
  - `y_366_direct`, `y_367_direct`, `y_368_direct` (direct power-series recurrence to $N = 368$)
- Note on twin repunit tower ($31 \le m \le 39$): values are produced by the quadratic shift evaluator and are exact modulo $3^{51}$ conditional on the omitted higher-order shift terms satisfying $v_3(s_{r3}B^3 e_3 + \cdots) \ge 51$ for all $q_b$.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25618981
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

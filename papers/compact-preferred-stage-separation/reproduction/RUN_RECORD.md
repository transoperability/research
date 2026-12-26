# Run record — version 1.0.2, 15 December 2026

Checks on the release sources. The published PDF was compiled with Tectonic.

| Step | Result | Details |
| --- | --- | --- |
| `shasum -a 256 -c SHA256SUMS` | PASS | 15/15 OK; archive file set equals SHA256SUMS |
| Baseline immutable artifacts (`proof_files/*.lean`, `raw/*.lrat.xz`, `witnesses/sec62_inf_witnesses.json`) | PASS | 5/5 byte-identical to version 1.0.1 |
| `python3 -I -B verification/verify_compact_af_sec62_inf.py` | PASS | `COMPACT_AF_SEC62_INF_VERIFIED lifted_orders=5 lrat_proofs=2 lrat_steps=6 positive_cases=2/2 negative_checks=4/4` |
| `python3 -I -B -O verification/verify_compact_af_sec62_inf.py` | PASS | Identical output to `-I -B` |
| `python3 -I -B verification/verify_stable_completion_and_counts.py` | PASS | `STABLE_COMPLETION_VERIFIED N_S10=177192271872 cf_S10=42 stb_HS10=8 excl_S10=34/34 drop02_S10=10 N_S10_prime=4292352000 stb_HS10_prime=10 excl_S10_prime=27/27 drop02_S10_prime=11 lifted_canon=5 closed_form=4 neg_1blocker=1/1` |
| `python3 -I -B -O verification/verify_stable_completion_and_counts.py` | PASS | Identical output to `-I -B` |
| Lean 4.35.0 | PASS | Both source files checked with warnings treated as errors. The new counting arguments in Section 5 are outside this formalization. |

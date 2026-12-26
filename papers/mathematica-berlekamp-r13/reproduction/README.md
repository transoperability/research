# Hadamard submatrix bounds for the Gale–Berlekamp switching game

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/berlekamp_constant_proof.md`
- `certificates/berlekamp_constant_proof_v10.md`
- `certificates/berlekamp_constant_proof_v2.md`
- `certificates/berlekamp_constant_proof_v3.md`
- `certificates/berlekamp_constant_proof_v4.md`
- `certificates/berlekamp_constant_proof_v5.md`
- `certificates/berlekamp_constant_proof_v6.md`
- `certificates/berlekamp_constant_proof_v7.md`
- `certificates/berlekamp_constant_proof_v8.md`
- `certificates/berlekamp_constant_proof_v9.md`
- `inputs/PRESEAL.sha256`
- `verification/BerlekampConstant.lean`
- `verification/BerlekampConstant_v10.lean`
- `verification/BerlekampConstant_v2.lean`
- `verification/BerlekampConstant_v3.lean`
- `verification/BerlekampConstant_v4.lean`
- `verification/BerlekampConstant_v4_r2.lean`
- `verification/BerlekampConstant_v5.lean`
- `verification/BerlekampConstant_v6.lean`
- `verification/BerlekampConstant_v7.lean`
- `verification/BerlekampConstant_v7_r2.lean`
- `verification/BerlekampConstant_v8.lean`
- `verification/BerlekampConstant_v9.lean`
- `verification/berlekamp_search.c`
- `verification/census_r57.py`
- `verification/farkas_certs_v6.json.gz`
- `verification/farkas_certs_v9.json.gz`
- `verification/focus_climb.c`
- `verification/mapping_berlekamp_constant.md`
- `verification/mapping_berlekamp_constant_v10.md`
- `verification/mapping_berlekamp_constant_v11.md`
- `verification/mapping_berlekamp_constant_v12.md`
- `verification/mapping_berlekamp_constant_v2.md`
- `verification/mapping_berlekamp_constant_v3.md`
- `verification/mapping_berlekamp_constant_v4.md`
- `verification/mapping_berlekamp_constant_v5.md`
- `verification/mapping_berlekamp_constant_v6.md`
- `verification/mapping_berlekamp_constant_v7.md`
- `verification/mapping_berlekamp_constant_v8.md`
- `verification/mapping_berlekamp_constant_v9.md`
- `verification/paley20_scan.c`
- `verification/paley_25_29.c`
- `verification/twisted_scan.c`
- `verification/verify_berlekamp_r13.py`
- `verification/verify_berlekamp_v10.py`
- `verification/verify_berlekamp_v5.py`
- `verification/verify_berlekamp_v6.py`
- `verification/verify_berlekamp_v7.py`
- `verification/verify_berlekamp_v7_r2.py`
- `verification/verify_berlekamp_v8.py`
- `verification/verify_berlekamp_v9.py`
- `verification/verify_berlekamp_v9_r2.py`
- `verification/verify_r13_bound64.py`
- `verification/verify_theorems_efg.py`
- `verification/verify_theorems_efg_r2.py`
- `verification/verify_witnesses_26_33_37_41.c`
- `witnesses/SHA256SUMS`
- `witnesses/alpha_witness_r13.json`
- `witnesses/v10_witness_hashes.json`
- `witnesses/witnesses_n13_to_n21.json`

## Sealed prediction

The sealed prediction file is not public; its SHA-256 is published as a commitment made before the computation (1 December 2026, 01:28 KST). See `inputs/PRESEAL.sha256`.

## Replay

Run from this folder:

- `/usr/bin/python3 -I -B verification/verify_berlekamp_r13.py`
- `/usr/bin/python3 -I -B verification/verify_berlekamp_r13.py`
- `$HOME/.elan/bin/lean verification/BerlekampConstant_v4_r2.lean`
- `/usr/bin/python3 -I -B verification/verify_theorems_efg_r2.py`
- `d=$(mktemp -d) && clang -O3 verification/paley_25_29.c -o $d/p2529 && $d/p2529`
- `$HOME/.elan/bin/lean verification/BerlekampConstant_v5.lean`
- `/usr/bin/python3 -I -B verification/verify_berlekamp_v5.py`
- `d=$(mktemp -d) && clang -O3 -mcpu=apple-m1 verification/verify_witnesses_26_33_37_41.c -lpthread -o $d/vw && $d/vw`
- `$HOME/.elan/bin/lean verification/BerlekampConstant_v6.lean`
- `/usr/bin/python3 -I -B verification/verify_berlekamp_v6.py`
- `$HOME/.elan/bin/lean verification/BerlekampConstant_v7_r2.lean`
- `/usr/bin/python3 -I -B verification/verify_berlekamp_v7_r2.py`
- `$HOME/.elan/bin/lean verification/BerlekampConstant_v8.lean`
- `/usr/bin/python3 -I -B verification/verify_berlekamp_v8.py`
- `$HOME/.elan/bin/lean verification/BerlekampConstant_v9.lean`
- `/usr/bin/python3 -I -B verification/verify_berlekamp_v9_r2.py`
- `$HOME/.elan/bin/lean verification/BerlekampConstant_v10.lean`
- `/usr/bin/python3 -I -B verification/verify_berlekamp_v10.py`
- `/usr/bin/python3 -I -B verification/verify_r13_bound64.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25536714

# Exact Closed-Form Plotkin Lower Bound and Explicit Linear-Redundancy Construction for Asymmetric Hamming-Weight Function-Correcting Codes (Version 1.0.2)

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)
- **Links:** [https://www.transoperability.com/](https://www.transoperability.com/) | [https://www.transoperability.org/](https://www.transoperability.org/)
- **Concept DOI:** `10.5281/zenodo.25577960`
- **Previous version:** `10.5281/zenodo.25577961` (v1.0.1)

## Summary
This package accompanies the Version 1.0.2 manuscript (December 24, 2026) building on Hareesh K. and B. Sundar Rajan (`arXiv:2612.37558v1`):
1. Exact closed form for `S(M, t)` for all `M >= 2` and `t >= M - 1`, giving the explicit lower bound `r_w(k, t_1, t_0) >= 3t + 11/3 - (4*sqrt(6)/3)*sqrt(t+1) - 2/(3*(M+1))` whenever `k + 1 >= M` for an odd `M` nearest to `sqrt(6(t+1)) - 1` (e.g., `k >= 2t` at `t >= 6`).
2. Explicit deterministic Sylvester-Hadamard Construction 3 parity family (applying the constant-weight observation of Construction 2 / Remark 6 of `arXiv:2612.37558v1`) achieving `r_w(k, t_1, t_0) <= 5t` for all `t, k >= 1`, strictly beating `n_lambda * t` for all `t >= 3` when `k >= 2t`. The constant `5` is essentially sharp for this repetition family (`r_Syl(65537) = 5t - 5`).

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_afcc_hamming_weight.py
python3 -I -S -B -O -W error verification/verify_afcc_hamming_weight.py
python3 -I -S -B -W error verification/verify_afcc_hamming_weight.py --negative 1
gcc -std=c99 -O3 -Wall -Wextra -Werror verification/verify_afcc_hamming_weight_c99.c -o /tmp/verify_afcc && /tmp/verify_afcc
```
Expected digest: `TOTAL_FNV1A_64=9c0e760f11db7de0`, `STATUS=PASS_ALL`.

Concept DOI: https://doi.org/10.5281/zenodo.25577960

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25614808

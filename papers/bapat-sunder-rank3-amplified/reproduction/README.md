# Rank-three Bapat–Sunder violations at orders 27 and 32, and exact regular angular frame spectrum

Exact certificates for three rank-three Gram matrices violating the real Bapat–Sunder eigenvalue property (orders 27 and 32), single-deletion checks for the stated order-27 witness, and a closed-form proof and verification of the exact rational spectrum of $F_A/\operatorname{per}(A)$ for regular angular frames of every order $n \ge 2$.

## Replay

From the extracted directory, check `sha256sum -c SHA256SUMS` and run:

- `python3 -I -B verification/rank3/verify_v07_bapat_sunder_amplified.py`
- `(cd verification/rank3 && python3 -I -B independent_recheck.py verify_v07_bapat_sunder_amplified.py)`
- `python3 -I -B verification/rank3/verify_angular_spectrum_v1.py`

## References

- Baseline v1.0.0: https://doi.org/10.5281/zenodo.24987679
- Chalmers (2026): https://arxiv.org/abs/2611.23269v1
- Author websites: https://www.transoperability.com/ · https://www.transoperability.org/

This archive accompanies version 1.0.1 of the paper, https://doi.org/10.5281/zenodo.25215904.

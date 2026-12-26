# physica-zauner-cond-cd (1.0.5)

Exact integer verification and unconditional proofs for Khodaiemehr's real-place unit-sign criterion `(C_d)` in Zauner's Galois reduction (`arXiv:2611.01524v1`):

- **Theorem 1 (`d = t^2 - 1`)**: Universal `R_t^x` order law (`6` for odd `d`, `12` for even `d`, `-1` omitted).
- **Theorem 2 (`d = t^2 + 3`)**: Universal `S_t^x` order law (`6` for odd `d`, `12` for even `d`, `-1` omitted), `gcd(c_omega, d') = 1` injectivity, `v_2(r) = 1`, and unconditional `(C_d)` for all `t >= 1`.
- **Theorem 3 (`r` parity & odd-`r` `(C_d)`)**: `r` is even iff `d = t^2 - 1` or `t^2 + 3`; unconditional `(C_d)` for all `d in P` and all `d >= 4` with `d == 1, 2 (mod 4)`.
- **Proposition 1**: Exact integer verification through `d = 1,000` (`997` cycles).

## Replay

```bash
python3 -I -S -B -W error verification/verify_zauner_cd_20261215.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25288633

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25548441

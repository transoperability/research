# Delsarte-Type Linear-Programming Lower Bounds and Barrier Ordering for Permutation-Invariant Qubit Codes (Version 1.0.1)

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)
- **Links:** [https://www.transoperability.com/](https://www.transoperability.com/) | [https://www.transoperability.org/](https://www.transoperability.org/)
- **Concept DOI:** `10.5281/zenodo.25579294`
- **Previous version:** `10.5281/zenodo.25579295` (v1.0.0)

## Summary
Version 1.0.1 adds explicit formulas, proofs, coefficient tables, and prior-art framing to the v1.0.0 release:
- Explicit normalized discrete Racah coefficients and Farkas dual criterion (Section 2).
- Prior-art comparison with Xiang (Zenodo 25005424, 9 Dec 2026) claiming `liminf n/t^2 >= 2.2` for `K=2` and the same `A_2`-barrier constant (not verified or refuted here).
- Full integer `alpha` coefficient table for `K in {2,3,4}` (`c_2=2.19`, `c_3=3.18`, `c_4=4.20`), `P_K` / `-Q_K` definitions, Taylor degree-4 bound, and `8` subintervals per certificate (`24` total, `768` positive entries).
- All 4 explicit single-length finite-`n` integer dual vectors `h` (`(3,1,11)`, `(2,2,17)`, `(3,2,26)`, `(2,3,31)`) with non-monotonicity caveat.
- Scoped barrier ordering `K < c_K < (2*sqrt(3)/pi)*K`; aligned Lean 4 comments to single-length exclusions only; added missing bibliography entries (Ouyang 2014, Pollatsek–Ruskai 2004, Aydin–Alekseyev–Barg, Xiang 2026).

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_pi_quantum_delsarte.py
python3 -I -S -B -O -W error verification/verify_pi_quantum_delsarte.py
python3 -I -S -B -W error verification/verify_pi_quantum_delsarte.py --negative 1
gcc -std=c99 -O2 -Wall -Wextra -Werror verification/verify_pi_quantum_delsarte_c99.c -o /tmp/verify_pi && /tmp/verify_pi
```
Expected aggregate digest: `TOTAL_FNV1A_64=88a1da0a0fed584d`, `STATUS=PASS_ALL`.

Concept DOI: https://doi.org/10.5281/zenodo.25579294

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25607879

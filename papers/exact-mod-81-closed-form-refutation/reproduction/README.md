# Exact Mod-81 Closed Form, Refutation of the Empirical Kummer-Type Valuation Law, and Breaking of Block Constancy in the Odd-Cycle Luce-Mixture Laurent Tower

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326`)
- **Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
- **Version:** `1.0.5` (26 December 2026; builds on v1.0.4 `10.5281/zenodo.25632162`, v1.0.3 `10.5281/zenodo.25603547`, and v1.0.2 `10.5281/zenodo.25553233`)
- **Prior Literature:** Elchin Suleymanov (2026), *Generic Identification of Finite Luce Mixtures from Menu Variation*, `arXiv:2612.24954v1` (`https://arxiv.org/abs/2612.24954v1`).
- **Prior Note with DOI:** H. C. Jung (2026), *HenselHalf* (`https://doi.org/10.5281/zenodo.25404958`); the other two prior internal notes remain `archival DOI pending`.

## Summary

Building on the exact quartic factorization and `Z[1/2]`-integrality of `S(t) = 6 r^(b)(t)^2`, this note derives the exact all-order mod-81 closed form for `y(sigma) := r^(b)(3*sigma)`:

    y(sigma)^2 == 1 + sigma/2 - 27*sigma^2 + 27*sigma^3 + 27*sigma^4  (mod 81)
    y(sigma)   == sqrt(1 + sigma/2) + 27 * delta(sigma)               (mod 81)

where `delta(sigma) == (sigma^2 + sigma^3 + sigma^5) * sum_{m>=0} binom(2m, m) sigma^(3m)  (mod 3)`.

This refutes both the all-order empirical Kummer-type valuation law of our prior note (not Kummer's 1852 theorem, which Theorem 2 uses) and length-3 block constancy via the explicit infinite family `m = 81*q' + 41` (all base-3 digits of `q'` in `{0, 1}`), where `v_3(binom(2m, m)) >= 4` yet `v_3(y_{3m}) = 3`, `v_3(y_{3m+1}) >= 4`, `v_3(y_{3m+2}) = 3`. The exact smallest counterexample is `m = 41` (`k = 123, 124, 125`), with true valuations `[3, 4, 3]` vs Kummer `[4, 4, 4]`.

Across `0 <= k < 1000`, the empirical Kummer-type law fails at **18 indices** total (8 drops and 10 rises, with 0 excess-3 cancellations):
- 6 drops from excess `>= 4` to `3` (Theorem 2, `q' = 0, 1, 3`): `k = 123, 125, 366, 368, 852, 854`.
- 2 drops from excess `5` to `4` (invisible mod 81, `m = 203`): `k = 609, 611`.
- 10 rises above the Kummer excess (invisible mod 81): `k = 204, 206, 367, 369, 447, 449, 690, 692, 933, 935`.

## Contents

- `paper/main.pdf`: A4 manuscript (compiled from `paper/main.tex` with `paper/fig_mod81_refute.pdf`).
- `verification/verify_mod81_refute.py`: Standalone, read-only, standard-library Python 3.9+ verifier (zero floats, zero assertions, zero writes).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -B verification/verify_mod81_refute.py
python3 -I -B verification/verify_mod81_refute.py --negative   # 3 built-in mutation controls, exits rc=1
```

Expected: `rc=0`, `stderr=0B`, `CHECKS_PASSED: 430/430`, stdout SHA-256 `2380f9d648c1d0f36ba4a87b5720db936500e3c4b181b0776e2bbcd843936562`.

## AI Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

- **Previous version (1.0.2):** https://doi.org/10.5281/zenodo.25553233
- **Previous version (1.0.3):** https://doi.org/10.5281/zenodo.25603547
- **Previous version (1.0.4):** https://doi.org/10.5281/zenodo.25632162
- **Concept DOI (all versions):** https://doi.org/10.5281/zenodo.25405105

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639427

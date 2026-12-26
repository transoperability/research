# Breaking the Quarter-Quadratic Barrier: Sidon-Interval Hybrid Apéry Sets (Version 1.0.0)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**ORCID:** 0009-0007-6512-3326  
**Version:** 1.0.0 | **DOI:** `10.5281/zenodo.25469446` | **License:** CC-BY-4.0

## Summary of Main Results

1. **Multiplicity Sidon-Interval Hybrid Family (`H_{h,s}`):** Breaks the `1/4` quadratic barrier to `1/3` (`liminf_{d->infty} T_max(d)/d^2 >= 1/3`), with exact Apéry drop `d_m = 1 + h + 2s`, unique maximizer `C* = 5m + h`, exact runner-up gap `2s + 1`, exact excess `t - e = 2hs + s^2 - 2s - 1`, and first breach of `d^2/4` at `d = 17` (`t - e = 74`, `74/289 > 1/4`).
2. **Exact `1/3` Shifted-Center Height-2 Ceiling:** Proves `|(R_1 + R_1) cap R_2| <= (d^2 - d + 1)/3` and, when `t(S) = |R_2|`, `t(S) - e(S) <= floor((d^2 - 4d + 1)/3)` for all height-2 multiplicity Apéry sets whose height-2 layer is symmetric about a shifted center `(m + h)/2` (`h >= 0`), attained to the last integer by `H_{h,s}` for every `d == 1, 2 (mod 3)` (`d >= 4`).
3. **Non-Multiplicity `1/3` Explosion and Positive Excess for All `d >= 8` (`H^{nm}_{h,s}`):** Adjoining `m - 1` yields `mu = m - 1 < m`, `d_m = 5 + h + 2s`, `t - e = 2hs + s^2 - 1`, exact runner-up gap `2s - 2` (`s >= 2`), a concrete `d = 8` witness (`m = 193, mu = 192, e = 185, t = 187, t - e = 2 > 0`) establishing positive non-multiplicity excess `T_max^{non-mult}(d) > 0` for all `d >= 8` (while the universal super-linear excess threshold `t - e > d - 2` remains `d >= 9` per prior step-boosted lifting, and `H^{nm}_{h,s}` itself enters the super-linear regime at `d = 11` with `t - e = 11 > 9`), a breach of `d^2/4` at `d = 38` (`t - e = 362`), and `liminf_{d->infty} T_max^{non-mult}(d)/d^2 >= 1/3`.
4. **All-`K` Fixed-Drop Lifting:** Replacing `M_B` by `M_B + 2K` (`K >= 0`) lifts both families to unbounded embedding dimension `e -> infty` while keeping `d_m`, `t - e`, and the runner-up gap strictly invariant.

## Verification

`verify_onethirdquad.py` uses only the Python 3 standard library (`fractions.Fraction` and exact integers; zero floats; zero external dependencies).

```bash
python3 -I -S -B verify_onethirdquad.py
python3 -O -I -S -B verify_onethirdquad.py
python3 -I -S -B verify_onethirdquad.py --full
python3 -I -S -B verify_onethirdquad.py --negative   # expects exit status 2
```

## Checksums

```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25469446

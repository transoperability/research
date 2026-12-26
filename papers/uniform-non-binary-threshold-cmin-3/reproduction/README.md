# The Uniform Non-Binary Threshold c_min = 3, the t <= 6s Monotonicity Law, and Exact Minimum Support |A|_min = 8 (v1.0.1)

- **Lineage / ID**: `SELF-24763403-H110` (resolves Open Question 3 of `SELF-24763403-H109`)
- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID**: https://orcid.org/0009-0007-6512-3326
- **Date**: December 20, 2026

## Main Results
1. **Lemma 1 (`lem:pf`)**: Exact partial fraction `(t W(2,a) + W(4,a))/W(3,a) = (a+3)/3 + 2(t+1)/(a+4)`.
2. **Lemma 2 (`lem:tail`)**: Pascal-telescoping strict increase of `(W(y,a) - W(4,a))/W(3,a)` for all `y >= 5`.
3. **Theorem 3 (`thm:law`)**: Universal `t <= 6s` monotonicity law for any connected `C4`-free graph with `k in {1,3}^V` and `D_block > 0`.
4. **Theorem 4 (`thm:witness`)**: Exact sharpness `c_min = 3`, `|A|_min = 8`, explicit 19-vertex tree `T_19`, exact ratio `R(a) = (a^2 + 7a + 60)/(15(a+4))`, unique global minimum `6/7` at `a=3`, symmetric tie `R(2)=R(4)=13/15`, and exact crossing `R(8)=1`.

## Verification
```bash
python3 -I -S -B verify_h110.py
python3 -I -B -O verify_h110.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25443662

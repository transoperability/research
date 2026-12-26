# Comb-Generator Non-Multiplicity Apéry Sets (v1.0.0)

**Title:** Comb-Generator Non-Multiplicity Apéry Sets: Exact $d \ge 3$ Positive Excess Threshold, Super-Linear Excess for All $d \ge 6$, and All-$K$ Drop-$3$ Lifting  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`)  
**Version:** `1.0.0` | **DOI:** `10.5281/zenodo.25469991` | **License:** `CC-BY-4.0`

## Summary of Results

1. **Exact $d \ge 3$ Positive Excess Threshold & All-$K$ Drop-$3$ Lifting (Theorem 3.1 & Corollary 3.2):** For every $K \ge 0$, the multi-generator height-$0$ family $\mathcal{D}_3(K)$ given by $S_{1,K} = \langle 9+2K, 10+2K, 12+2K, \dots, 13+3K \rangle$ at $m = 13+3K > \mu = 9+2K$ achieves $e = 4+K$, $t = 5+K$, $t - e = 1 > 0$, $d_m = 3$, unique center $C^* = 3m = 39+9K$, and exact runner-up gap $\Delta = 1$ ($K = 0$) and $\Delta = 3$ ($K \ge 1$). Combined with the universal drop-$2$ ceiling $t \le e$, this settles $T_{\max}^{\mathrm{non\text{-}mult}}(d) > 0 \iff d \ge 3$.
2. **Comb-Generator Family $\mathcal{G}_b$ & Super-Linear Excess for All $d \ge 6$ (Theorem 4.1 & Corollary 4.2):** For every $b \ge 1$, $S_b = \langle \mu, \mu+1, \mu+3, \dots, \mu+2b+1, \mu+2b+2 \rangle$ ($\mu = 4b+5$, $m = 6b+7$) has $e = b+3$, $t = 3b+2$, $t - e = 2b-1$, and undergoes a sharp center-switching phase transition at $b = 2 \to 3$ between $N(3m) = 4b+6$ and $N(3m+\mu) = 5b+4$. For all $b \ge 3$ ($d = b+3 \ge 6$), $C^* = 3m+\mu = 22b+26$ leaves only $H^{-1}(0)$ unmatched, yielding $d_m(S_b) = d$, $\Delta = \min(d-5, 5)$, and $t(S_b) - e(S_b) = 2d - 7 > d - 2$ for every $d \ge 6$.

## Verification Commands

All verification uses only the Python 3 standard library (`fractions`, `sys`) with zero floating-point arithmetic and zero `assert` statements:

```bash
# 1. Verify checksums
sha256sum -c SHA256SUMS.txt

# 2. Default exact verification (D_3(K) K=0..10, G_b b=1..12, margin d=6..120)
python3 -I -S -B verify_exactdrop3.py

# 3. Byte-identical check under -O
python3 -O -I -S -B verify_exactdrop3.py

# 4. Extended exact sweep (D_3(K) K=0..20, G_b b=1..25, margin d=6..200)
python3 -I -S -B verify_exactdrop3.py --full

# 5. Negative trap suite (4 mathematical traps; expected exit code 2)
python3 -I -S -B verify_exactdrop3.py --negative
```

## Release Contents

- `exactdrop3_1.0.0.pdf` — Compiled manuscript (9 pages)
- `exactdrop3_1.0.0.zip` — Complete source and verification archive (`exactdrop3_1.0.0/`)
- `verify_exactdrop3.py` — Standalone exact integer and rational verifier
- `README.md` — Usage and verification guide
- `SHA256SUMS.txt` — SHA-256 checksums for release files

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25469991

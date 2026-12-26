# Mixed-Center Non-Multiplicity Apéry Sets (v1.0.1)

**Title:** Mixed-Center Non-Multiplicity Apéry Sets: Positive Excess for All $d \ge 4$, Exact $t - e \le d - 3$ Sharpness, $d = 3$ Rigidity, and All-$K$ Fixed-Drop Lifting  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`)  
**Version:** `1.0.1` | **Previous version:** `doi:10.5281/zenodo.25469663` | **DOI:** `10.5281/zenodo.25484975` | **License:** `CC-BY-4.0`

## Summary of Results

1. **Exact $(1,2)$-Mixed-Center Ceiling & $d = 3$ Rigidity (Theorem 3.1):** For any height-$(0,1,2)$ non-multiplicity Apéry set in the minimal frame ($H[0] = H[m - 1] = 0$, $H[m - 2] = 1$, $H[r] \in \{1, 2\}$ for $1 \le r \le m - 3$) with $t(S) = |H^{-1}(2)|$ and Apéry drop $d = d_m(S)$ attained at a $(1,2)$-dominant center $C^*$, we prove $t(S) - e(S) \le d - 3$. In particular, $t(S) \le e(S)$ holds rigidly at $d = 3$.
2. **All-$K$ Sharp Families at $d \in \{4, 5, 6\}$ (Theorem 4.1):** Three infinite families $\mathcal{M}_4(K), \mathcal{M}_5(K), \mathcal{M}_6(K)$ ($K \ge 0$) at $C^* = 4m - 1$ attain $t(S) - e(S) = d - 3 \in \{1, 2, 3\}$ with exact runner-up gaps $\Delta \in \{1, 2, 1\}$ and unbounded embedding dimension $e(S) \to \infty$. Base witness at $d = 4$: $S = \langle 9, 10, 12, 13 \rangle$ ($m = 10, \mu = 9, e = 4, t = 5, d_{10}(S) = 4, t - e = 1 > 0$).
3. **Positive Non-Multiplicity Excess for All $d \ge 4$ (Corollary 4.2):** Combined with the reflection-aligned family for $d \ge 6$, $T_{\max}^{\mathrm{non\text{-}mult}}(d) > 0$ holds for every integer $d \ge 4$ (while the super-linear excess threshold $t - e > d - 2$ remains $d \ge 8$).

## Build Record
- **Compiler:** `pdflatex` (pdfTeX-1.40.24)
- **CreationDate:** Mon Dec 21 10:40:21 2026 UTC
- **Pages:** 10 (A4, 0 warnings, 0 overfull boxes)
- **PDF Size:** 450200 bytes
- **PDF SHA-256:** `aac686bd62ae4854f07444cfcc892895d6e05c182791174334bf88068bd6fc30`

## Verification Commands

All verification uses only the Python 3 standard library (`fractions`, `sys`) with zero floating-point arithmetic and zero `assert` statements:

```bash
# 1. Verify checksums
sha256sum -c SHA256SUMS.txt

# 2. Default exact verification (d = 3..60 ceiling, base witnesses, K = 0..7 lifting)
python3 -I -S -B verify_mixedpos4.py

# 3. Byte-identical check under -O
python3 -O -I -S -B verify_mixedpos4.py

# 4. Extended exact sweep (d = 3..120 ceiling, K = 0..15 lifting)
python3 -I -S -B verify_mixedpos4.py --full

# 5. Negative trap suite (4 mathematical traps; expected exit code 2)
python3 -I -S -B verify_mixedpos4.py --negative
```

## Release Contents

- `mixedpos4_1.0.1.pdf` — Compiled manuscript (10 pages)
- `mixedpos4_1.0.1.zip` — Complete source and verification archive (`mixedpos4_1.0.1/`)
- `verify_mixedpos4.py` — Standalone exact integer and rational verifier (byte-identical to Version 1.0.0)
- `README.md` — Usage, build record, and verification guide
- `SHA256SUMS.txt` — SHA-256 checksums for release files

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25484975

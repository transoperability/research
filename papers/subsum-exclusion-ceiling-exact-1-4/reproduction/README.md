# The Subsum-Exclusion Ceiling, Exact 1/4 Sharpness for Height-2 Symmetric Apéry Sets, and Super-Linear Non-Multiplicity Excess for All d >= 15

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0 | **DOI:** `10.5281/zenodo.25621338` | **License:** CC-BY-4.0

## Summary

This release package contains the complete LaTeX manuscript, compiled PDF, figure generation script, citation metadata, checksums, and standalone pure-integer/`fractions.Fraction` verifier for three main results on the positive syzygy-box Apéry drop $d_m(S)$ and type-minus-embedding excess $t(S) - e(S)$:

1. **Unconditional Subsum-Exclusion Ceiling (Theorem 2.2):** For every numerical semigroup $S \ne \mathbb{N}$ and every minimal generator $m \in G(S)$, $0 \notin P$ unconditionally for $\delta \in S$, every proper non-empty subsum of every minimal-generator factorization of $v \in P_{\mathrm{red}}$ lies in $A_{\mathrm{gen}} = A \cap \langle A_0 \rangle$, and $t(S) - e(S) \le |M \setminus G(S)| + |(A_{\mathrm{gen}} + A_{\mathrm{gen}}) \setminus A_{\mathrm{gen}}| - |A_0| - 1$. This yields a ten-line proof of $T_{\max}(4) = 2$ and exact structural rigidity at $d = 5$.
2. **Exact $\lfloor k^2 / 4 \rfloor$ Height-2 Symmetric Ceiling (Theorem 3.1):** Every height-2 symmetric Apéry set generated at height 1 with $|R_1| = k$ obeys $|R_2| \le \lfloor k^2 / 4 \rfloor$ for both parities of $k$.
3. **Shifted-Start Non-Multiplicity Family $N^*_{h,b}$ and All-$K$ Lifting (Theorems 4.2 & 5.1):** Achieving $d_m = 2h + b + 1$ and $t - e = hb - b - 4$, this family strictly beats the prior non-multiplicity family $N_{h,b}$ by $+2h - 3$ and establishes super-linear excess $t(S) - e(S) > d - 2$ for all $d \ge 15$ (first witness: $N^*_{4,6}$, $m = 41$, multiplicity $40$, $e = 14$, $t = 28$, $d = 15$, $t - e = 14 > 13$), lifted to all $K \ge 1$ via an exact $(K-1)$-element cancellation between $e$ and $t$.

## Verification

Run the standalone zero-dependency verifier (Python 3.9+):

```bash
python3 -I -S -B verify_subsumbound.py            # Default certification (42 semigroups + 4 Q-Gram checks)
python3 -O -I -S -B verify_subsumbound.py         # Byte-identical optimized run
python3 -I -S -B verify_subsumbound.py --negative # Four falsification traps (exits 2)
python3 -I -S -B verify_subsumbound.py --full     # Extended sweep (64 semigroups up to d=26, K=4)
```

Verify archive checksums:

```bash
sha256sum -c SHA256SUMS.txt
```

## Package Contents

- `subsumbound_1.0.0.pdf` — Compiled 10-page manuscript
- `subsumbound_1.0.0.zip` — Self-contained source archive (`subsumbound_1.0.0/` with 8 entries including inner `SHA256SUMS.txt`)
- `verify_subsumbound.py` — Standalone exact rational verifier
- `README.md` — This file
- `SHA256SUMS.txt` — SHA-256 checksums for the release siblings

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25621338

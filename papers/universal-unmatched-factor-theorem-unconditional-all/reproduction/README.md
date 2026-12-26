# The Universal Unmatched-Factor Theorem: Unconditional All-Height Quadratic Type Ceiling ($T_{\max}(d) \le \binom{d-1}{2}$), Exact Drop-3 Rigidity ($T_{\max}^{\mathrm{mingen}}(3) = 1$), and the Two-Sided $[1/3, 1/2]$ Asymptotic Bracket

- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID `0009-0007-6512-3326`)
- **Homepage**: <https://www.transoperability.com/> · <https://www.transoperability.org/>
- **Version**: 1.0.0 (`doi:10.5281/zenodo.25470020`)
- **License**: CC-BY-4.0

## Summary of Results

This package contains the LaTeX source, compiled PDF (`univquadbound_1.0.0.pdf`), vector figure (`fig_univquadbound.pdf`), and standalone exact integer/rational verification script (`verify_univquadbound.py`) for the Universal Unmatched-Factor Theorem:

1. **Unmatched-Factor Lemma (Lemma 2.1)**: For every numerical semigroup $S \ne \mathbb{N}$, every $m \in S \setminus \{0\}$, and every maximizing pair-sum center $C^*$ with matched set $M$ and unmatched set $U$ ($|U| = d_m(S)$), if $0 \in M$ then $P \cap M \subseteq \{C^*\}$; and if $w \in P \cap M$ has a decomposable partner $v = C^* - w = a + b$ ($a, b \in S \setminus \{0\}$), then $a, b \in U \setminus \{0\}$.
2. **Universal All-Height Quadratic Type Ceiling (Theorem 3.1)**: For every $S \ne \mathbb{N}$ and every $m \in S \setminus \{0\}$ with $\delta_m = \mathbf{1}_{m \in \operatorname{MinGen}(S)}$,
   - $t(S) - e(S) \le d - 1 - \delta_m$ for $1 \le d \le 4$,
   - $t(S) - e(S) \le \binom{d - 1}{2} - \delta_m$ for $d \ge 4$,
   - and $t(S) \le d + 1$, $t(S) - e(S) \le d - 2$ whenever $0 \in M$.
3. **Corollaries 3.2--3.5**:
   - Exact drop-3 rigidity at minimal generators: $T_{\max}^{\mathrm{mingen}}(3) = T_{\max}^{\mathrm{non\text{-}mult, mingen}}(3) = 1$.
   - Super-linear excess ($t - e > d - 2$) is impossible at $d = 4$ for every minimal generator $m \in \operatorname{MinGen}(S)$.
   - Every super-linear witness must have $C^* \notin \operatorname{Ap}(S, m)$ ($0 \in U$).
   - Unconditional two-sided asymptotic bracket across all Ap\'ery heights: $1/3 \le \liminf_{d\to\infty} T_{\max}^{\mathrm{non\text{-}mult}}(d)/d^2 \le \limsup_{d\to\infty} T_{\max}(d)/d^2 \le 1/2$.

## Verification Commands

The verifier uses only Python's standard library (`fractions`, `sys`) with zero floating-point arithmetic and zero `assert` statements:

```bash
python3 -I -S -B verify_univquadbound.py
python3 -O -I -S -B verify_univquadbound.py
python3 -I -S -B verify_univquadbound.py --full
python3 -I -S -B verify_univquadbound.py --negative
```

Expected outcomes: exit code `0` (`TOTAL_DEFECTS=0`) for default, `-O` (byte-identical to default), and `--full`; exit code `2` (`NEGATIVE_TRAPS_CAUGHT=4/4`) for `--negative`.

## Checksums

```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25470020

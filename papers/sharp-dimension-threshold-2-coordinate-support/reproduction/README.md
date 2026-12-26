# Sharp Dimension Threshold for 2-Coordinate Support Separability in Self-Loop-Free Asynchronous Boolean Networks

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Web:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.0`

## Main Results

1. **Robbins–Separation Characterization (Theorem 1, Corollary 1):** Two disjoint subsets $A,B\subset Q_n$ ($|A|,|B|\ge 2$) form the exact BSCC pair of a self-loop-free asynchronous Boolean network ($f_i(x)=f_i(x\oplus e_i)$) if and only if $Q_n[A]$ and $Q_n[B]$ are $2$-edge-connected and $d_H(A,B)\ge 2$. Moreover, $d_H(A,B)\ge 2$ holds for all distinct BSCCs (including fixed points), yielding $|A|+|B|\le 2^n-n$.
2. **Spanning-Tree Projection-Cut Lower Bound (Theorem 2):** Every connected $k$-covering subset $A\subseteq Q_n$ satisfies $|A|\ge 2^k+(n-k)\lceil(2^k-1)/k\rceil$, giving $|A|\ge 2n$ for $k=2$ and $|A|\ge 3n-1$ for $k=3$.
3. **Exact $Q_4$ Profile, $Q_5$ Double-Ball Classification & $n=5$ $2$-Covering Impossibility (Lemma 1, Theorems 3–4):** Every $A\subseteq Q_5$ with $|A|\ge 10$ and $|N_1[A]|\le 22$ has $|A|=10$, $|N_1[A]|=22$, and is a union of two closed $1$-balls $B_1(x)\cup B_1(y)$ with $d_H(x,y)\in\{1,2\}$ ($240$ sets: $80$ edge-balls missing $6$ coordinate pairs, $160$ distance-$2$ double $1$-balls with $6$ leaves missing $3$ pairs). None is $2$-covering.
4. **Projection Hull Exclusion & Unconditional $2\le n\le 5$ Separability (Theorem 5, Corollary 2):** Exhaustive verification over $D_n=\{x\in Q_n:(x_0,x_1)\ne(1,1)\}$ for $n=2,3,4,5$ ($7$, $63$, $4{,}095$, and $16{,}777{,}215$ subsets, $0$ solutions) rules out every separated non-$2$-covering pair, proving unconditionally that no self-loop-free asynchronous Boolean network on $Q_n$ ($2\le n\le 5$) admits two distinct BSCCs with identical $2$-coordinate projection supports.
5. **Sharp All-$n\ge 6$ Realization & Boundary Behavior (Theorem 6, Propositions 1–2):** For every $n\ge 6$, $(C_{2n}, C_{2n}\oplus(e_0\oplus e_2\oplus e_4))$ achieves $d_H=2$ and $m_{\mathrm{cov}}^{\mathrm{slf}}(n,2)=2n$. Permitting self-dependence flips $n=4,5$ to realizable at $d_H=1$, whereas $n=2$ and $n=3$ remain unconditionally impossible even with self-dependence (Proposition 2).

## Bundle Contents

- `paper/main.tex` — LaTeX source
- `paper/main.pdf` — Compiled PDF
- `verification/verify_slf_2covering_threshold.py` — Zero-dependency exact-integer Python 3 verifier
- `verification/verify_projection_hull_exclusion.cpp` — Zero-dependency C++20 exhaustive verifier ($n=2..5$)
- `RUN_RECORD.md` — Exact build, verification, and checksum log
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — Root SHA-256 manifest covering all 7 non-manifest files

## Quick Verification

From the unpacked root directory:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_slf_2covering_threshold.py
python3 -I -B -O verification/verify_slf_2covering_threshold.py
g++ -std=c++20 -Wall -Wextra -Werror -O0 verification/verify_projection_hull_exclusion.cpp -o /tmp/verify_hull_O0 && /tmp/verify_hull_O0
g++ -std=c++20 -Wall -Wextra -Werror -O3 verification/verify_projection_hull_exclusion.cpp -o /tmp/verify_hull_O3 && /tmp/verify_hull_O3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25609831

# Changelog

## 1.0.2

Post-release review corrections applied to version 1.0.1 (`doi:10.5281/zenodo.25511062`; concept record `doi:10.5281/zenodo.25454218`):

- **Remark 3.2 (Exact Equivalence and Multi-Pivot Freedom)**: Corrected the claim that larger pivots yield smaller $V_p$; noted that other pivots yield alternative complete boxes with a different shape and $V_p$ may decrease or increase (e.g., $a=(3,5)$ drops from $3$ at $p=0$ to $2$ at $p=1$, whereas $a=(6,7,8,9)$ rises from $4$ to $5$).
- **Section 4.1 (Lorentz lift midpoint rank)**: Scoped the claim that raising $V_j$ ($j \neq 0$) by $1$ or $2$ above $V_j^{\mathrm{Ap},0}$ yields full midpoint rank $s$ to several tested tuples, noting it is not automatic (e.g., for $a=(3,5)$ the boxes $(5,4)$ and $(6,5)$ have midpoint rank $1$), and clarified affine dimension $s-1$ on the hyperplane versus linear span dimension $s$ for the homogenized lift.
- **Abstract (redundant-generator pinning)**: Replaced "redundant generators pin cleanly to $V_j = 1$" with "generators unused by the chosen Apéry witnesses pin to $V_j = 1$ (and the witnesses can always be chosen over a minimal generating subset, so that redundant generators are pinned)".
- **Introduction, second paragraph (pairwise-circuit margin)**: Removed the inaccurate "only when" necessity claim for pairwise coprimality; stated that for pairwise coprime $a$ one has $\Delta_q = \sum_{p \neq q} a_p$ (order $s \max_i a_i$ when comparable in size), while common factors can make $\Delta_q$ much smaller.
- **Metadata**: Updated version to `1.0.2` with placeholder DOI `10.5281/zenodo.25546673` and labelled `Previous public version (1.0.1): doi:10.5281/zenodo.25511062`.
- **Unchanged files**: `verify_aperypivot_frob.py` and `fig_aperypivot_frob.pdf` are unchanged byte-for-byte from version 1.0.1.

## 1.0.1

Post-release review corrections applied to version 1.0.0 (`doi:10.5281/zenodo.25454218`):

- **Introduction (pairwise-circuit margin asymptotic)**: Replaced the inaccurate general $\Theta(s \max_i a_i)$ claim for $\Delta_q(a)$ with the exact upper bound $\Delta_q(a) \le (s - 1)\max_i a_i$, clarified when order $s \max_i a_i$ occurs (pairwise coprime, comparable size), gave explicit examples ($a=(2,3,1000003)$ and primitive $a=(pq,qr,pr)$), and corrected the general box-volume bound to $O((2 s \max_i a_i)^s)$. All Table 1 values and quoted volumes ($1.48 \times 10^6$, $6.65 \times 10^{10}$) remain unchanged.
- **Proposition 4.1(a) and Table 1 (non-blocking clarifications)**: Noted that when Apéry elements admit multiple factorizations (e.g., $16 = 7+9 = 8+8$ for $(6,7,8,9)$), Table 1 and Proposition 4.1 reflect the specific witness family selected by the verifier, while Theorem 3.1 applies to any valid family.
- **Section 6 Discussion (non-blocking clarifications)**: Scoped the $4$-to-$9$ orders-of-magnitude volume compression explicitly to the benchmarked tuples with $s \ge 4$ (noting $5.0\times$ for $s=2$ and $542.5\times$ for $s=3$), and scoped 1-unit sharpness explicitly to the two worked tuples in Proposition 4.1.
- **Metadata and author block**: Updated version to `1.0.1`, added `www.transoperability.org` to the author block, and removed the abbreviated keyword from PDF metadata.
- **Unchanged artifacts**: `verify_aperypivot_frob.py` and `fig_aperypivot_frob.pdf` are unchanged byte-for-byte from version 1.0.0.

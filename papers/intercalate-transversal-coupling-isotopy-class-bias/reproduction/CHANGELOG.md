# Changelog

## 1.0.1
- Fixed the abstract Hamming distance statement to use the cyclic reference square $C_{r,c} \equiv r+c \pmod n$, giving $\mathbb{E}_{P_{\mathrm{seq}}}[d_H(C,L)] = n(n-2)$ (verified $3, 8, 15$ for $n = 3, 4, 5$).
- Added bibliography and classical attributions for McKay--Meynert--Myrvold (2007), Jacobson--Matthews (1996), and Kwan--Sudakov (2018), explicitly distinguishing cited two-class isotopy classification from exhaustive verification of masses, moments, and branching profiles.
- Added Corollary 2 giving $\mathbb{E}_{P_{\mathrm{seq}}}[I(L)] \ge \binom{n}{2} D_{n-2}/D_n$ for all $n \ge 4$ ($2/3, 5/11, 27/53, 154/309 \to 1/2$), Hall's theorem extension context for row-by-row sampling, sharpness note for $T(\mathbb{Z}_p) \ge p(p-2)$ ($p=5$: $15$; $p=7$: $133$), and full square-level $\mathrm{TV}/\chi^2$ divergences alongside isotopy-class divergences.
- Narrowed the abstract claim to exact bias at $n \in \{4,5\}$ and added an Open Questions section.
- Expanded `verification/verify.py` to check variances, isotopy-class and full square-level divergences, branching profiles, cyclic reference Hamming distances, corollary floor values, $T(\mathbb{Z}_5)=15$ and $T(\mathbb{Z}_7)=133$, witness JSON consistency, and three negative-control flags.
- Standardized manuscript formatting to A4 with house author signature, Keywords, Key idea box, verbatim AI-tools disclosure, and Acknowledgments.

- Following post-release review, corrected the $n=4$ full square-level reverse chi-square divergence from $1/9$ to $\chi^2(U\|P_{\mathrm{seq}})=1/8$ in the abstract and Section 3 (keeping $\chi^2(P_{\mathrm{seq}}\|U)=1/9$), and removed the permissive fallback from the $n=4$ divergence assertion in `verification/verify.py`.

## 1.0.0
- Initial version proving the $2$-cycle forcing bound $I(L) \ge c_2(L_1)$, prime cyclic bounds, exact affine coupling for $n \in \{4,5\}$, and the $n=4 \to 5$ transversal sign reversal.
- Following post-release review, narrowed the abstract non-uniformity wording to $n=4$ and $n=5$ and corrected the order-$6$ isotopy class count in Section 6 from $12$ (main classes) to $22$.

# Changelog

## 1.0.1
- Following a post-release review, sharpened Open Question 1 to state the explicit telescoping exclusion criterion (`qg != t` for a unique involution `t` in `H`, else `qg != 0`), removed "Universal" from the Section 2 heading, and moved the exact verbatim `Use of AI tools.` paragraph immediately before References.
- Added four bibliographic citations (Wiese--Boche 2023, Pott--Schmidt--Zhou, Anbar--Meidl, Erd\H{o}s--Tur\'an 1941) and clarified the contribution as the elementary character-free proof of cyclic non-resolvability plus the exact order-25 counts, orbits, and omitted-subgroup profile dichotomy.
- Added explicit definitions and proof of the $1/q$-ACFU hash equivalence ($f(x,s)=c \iff x+s \in B_c$), $K_q$-resolvability, $rK_q$-resolvability, and purely $K_q$-free partitions.
- Documented the order-25 enumeration procedure (translation invariance $M_{B+t}=M_B$, exact-cover recursion, $\times 5!$) and added the omitted-subgroup profile dichotomy for $(\mathbb{Z}/5\mathbb{Z})^2$ ($120$ translate families vs. $12{,}000$ partitions with five distinct omitted subgroups, $0$ intermediate).
- Added the affine orbit classification to Table 1 ($3$ orbits of size $500$ in $\mathbb{Z}/25\mathbb{Z}$ with representatives $\{0,1,3,7,12\}$, $\{0,1,3,7,17\}$, $\{0,1,3,15,21\}$ and $30$ omitted sets of multiplicity $50$; $1$ $\mathrm{AGL}(2,5)$ orbit in $(\mathbb{Z}/5\mathbb{Z})^2$ with $6$ omitted subgroups of multiplicity $100$).
- Extended Proposition 2 from odd primes $p$ to odd prime powers $q = p^k$ over $\mathbb{F}_q^2$, added sharpness at $q=2$ ($\{0,1\}$ in $\mathbb{Z}/4\mathbb{Z}$), inserted the transversal justification and unique order-$q$ subgroup corollary in Theorem 1, and added three open questions including the general coset-sum necessary condition $qg + \sum_{h\in H} h = 0$.
- Upgraded `verification/verify.py` with an internal AST audit, $\mathbb{F}_9^2$ check, $q=2$ sharpness check, orbit and $H$-profile verification, witness cross-checking, three negative controls (`--negative-bad-block`, `--negative-bad-count`, `--negative-bad-witness`), and fail-closed exit code 2 for unknown arguments; tightened the Section 5 description of the arithmetic congruence check.
- Updated cover date, 4-line `.com`-only author signature, Keywords + Key idea box, verbatim Use of AI tools disclosure, and Acknowledgments numbering (`Theorems 1 and 3 and Proposition 2`).

## 1.0.0
- Initial publication (doi:10.5281/zenodo.25421517).

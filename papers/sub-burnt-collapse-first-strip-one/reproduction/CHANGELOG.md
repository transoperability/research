# Changelog

## 1.0.0 (2026-12-26)
- Replaced Reference [1] with the Crossref-verified paper: S. A. Blanco, C. Buehrle, and A. Patidar, "On the number of pancake stacks requiring four flips to be sorted", *DMTCS* **21**(2), 2019, `doi:10.23638/DMTCS-21-2-5`.
- Inserted self-contained Lemma (generalized sub-burnt collapse of $\sigma(a,2,\ldots,2;n)$ in $2m-1$ flips) and its proof immediately after Theorem 1, and updated the proof of the single-long-strip collapse theorem to cite it directly.
- Removed `-rc1` and `(internal)` from the Page 1 header/date of the PDF and removed the internal work ID from line 1 of `verification/verify.py`.

## 1.0.0 (2026-12-16)
- Proved Theorem 1 (first-strip-one inversion $T_{b,r}$ in $2r-2$ flips) and Theorem 2 (universal collapse $d(\Lambda_{r,b,m,n}) \le 2m-1$ when $\ell_1 = 1$ and at most one post-first strip has length $\ge 3$).
- Established Corollary 1 (necessity of at least two post-first strips of length $\ge 3$ when $\ell_1 = 1$ for $d = 2m$).
- Added pure-integer AST 7-Zero verifier (`verification/verify.py`) checking 450 constructive instances, all 409,112 permutations in $S_2 \cup \dots \cup S_9$, and 3 negative controls.

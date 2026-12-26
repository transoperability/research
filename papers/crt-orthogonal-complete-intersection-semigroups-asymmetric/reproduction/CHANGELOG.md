# Changelog

## 1.0.3 (2026-12-23)
Post-release review revision of `1.0.2` (`doi:10.5281/zenodo.25546571`; version `1.0.1` `doi:10.5281/zenodo.25510603`; version `1.0.0` `doi:10.5281/zenodo.25446147`); `verify_crtbox_frob.py` and `fig_crtbox_frob.pdf` are unchanged.

- **Section 6, Open Problem (1):** Corrected the vacuous phrasing regarding non-coprime leave-one-out GCDs. Since the leave-one-out GCDs $d_j$ of any coprime tuple are pairwise coprime ($a_j = c_j \prod_{i \ne j} d_i$, with CRT-orthogonality corresponding to $c_1 = \dots = c_s = 1$), the open problem now asks to extend Theorems 2.1 and 2.2 to arbitrary gluing-tree complete-intersection numerical semigroups that are not CRT-orthogonal. All theorems, the corollary, all tables, and the verifier are unchanged.
- **Metadata and author block:** Updated version to `1.0.3` (December 23, 2026), shortened author URL text to `transoperability.com · .org`, labeled the pending Zenodo DOI placeholder and previous public version (`1.0.2`, `doi:10.5281/zenodo.25546571`), and removed the placeholder DOI from `CITATION.cff`.

## 1.0.2 (2026-12-23)
Post-release review revision of `1.0.1` (`doi:10.5281/zenodo.25510603`; version `1.0.0` `doi:10.5281/zenodo.25446147`); `fig_crtbox_frob.pdf` is unchanged.

- **Non-CRT-orthogonal vs. non-complete-intersection labelling (Abstract, Section 3, Table 3 caption, Section 5, Open Problem 2, README, and verifier Suite 3 labels):** Relabelled the six triples in Table 3 as *non-CRT-orthogonal triples (each is a complete intersection by gluing)*, since each satisfies the gluing criterion. Added two verified strict-excess examples outside complete intersections: $a = (4, 15, 25)$ ($\max_j d_j = 5, V_{\mathrm{perm}} = 10$) and $a = (5, 18, 24)$ ($\max_j d_j = 6, V_{\mathrm{perm}} = 12$). Computational logic in `verify_crtbox_frob.py` is unchanged.
- **Section 3, threshold qualification:** Qualified $V_{\mathrm{perm}}(a) = d_1$ before Table 3 with the non-empty critical-hole condition $\sum_{j=2}^s a_j \ge (2s - 3)a_1 + 2$ matching Corollary 2.3(b).
- **Introduction, last paragraph:** Scoped the coverage statement to caps with $V_j \ge d_j$ or $V_j = d_j - 1$, noted that full rank of the $(r + s) \times (r + s)$ orbit matrices is certified on the tested chambers, and stated explicitly that the missing set for $V_j \le d_j - 2$ remains open.
- **Minor & metadata updates:** Replaced the undefined term "Fibonacci chambers" in the Abstract with "positive-side weight chambers"; updated version to `1.0.2`, added `www.transoperability.org` to the PDF author block, set DOI placeholder `doi:10.5281/zenodo.25615265`, and labelled previous public version `1.0.1` and version `1.0.0`.

## 1.0.1 (2026-12-22)
Post-release review revision of `1.0.0` (`doi:10.5281/zenodo.25446147`); `verify_crtbox_frob.py` and `fig_crtbox_frob.pdf` are unchanged.

- **Abstract & Introduction (permanent threshold scoping):** Qualified `V_perm(a) = d_1` with the condition `sum_{j=2}^s a_j >= (2s - 3)a_1 + 2` (matching Corollary 2.3(b)) and tempered the coverage wording in the Abstract, Introduction, and Section 5 to distinguish proved theorems from finite verified witness suites.
- **Introduction, s = 2 background:** Corrected the coprime-pair statement to distinguish `a_2 >= a_1 + 2` (`V_perm(a_1, a_2) = a_2`, checked for `a_1 <= 8, a_2 <= 13`) from consecutive pairs `a_2 = a_1 + 1` (hole-free window, `V_perm = 1`).
- **Theorem 4.1(a), (b) & Proof (full-rank scoping):** Scoped nonvanishing of `det M != 0` to the exact Bareiss determinants certified on the listed witness chambers; noted that a general proof for every chamber remains open.
- **Proof of Theorem 4.1(b) (CRT hypothesis):** Replaced the invalid parenthetical equivalence `gcd(Q, prod d_j) = 1 (equivalently d_j ∤ Q)` with the valid appeal to the second half of the proof of Theorem 2.2 under `d_j ∤ Q` for all `j in J`.
- **Metadata hygiene:** Updated PDF version header to `Version 1.0.1` and removed bare abbreviation from PDF keywords.

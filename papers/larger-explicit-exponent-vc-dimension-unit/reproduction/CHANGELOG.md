# Changelog

## 1.0.2 (2026-12-26)
- **Proof repair (Theorem 2(3)):** Separated $r = 14$ explicitly as the single-round schedule $M_0 = 10$ ($d = 10 = (10/9)\cdot 3^{14/7}$) before writing $r \ge 15$ as $r = 7L - 3 + M$ with $L \ge 2$, $M \in \{4,\dots,10\}$.
- **Proof repair (Lemma 1(2)--(3)):** Enumerated all two-step origin differences $(2,2,0),(1,2,1),(1,1,0),(2,1,-1)$ to justify the no-skip claim, and replaced the imprecise selector/ground origin-distance sentence with exact $x$-coordinate bounds ($O_x \ge 1$ outside $\mathcal{L}_0$ and $O_x \le O^{(L)}_x - 1$ outside $\mathcal{L}_{\mathrm{last}}$).
- **Padding Lemma (`lem:pad`):** Added a radius-monotonicity lemma showing that any schedule shattering $d$ points at radius $R$ also shatters them at every $r \ge R$ via selector chains $(-s,-s,0,\dots,0)$, raising the $3$D lower-bound constant to $4/3^{8/7} \approx 1.1397$ for all $r \ge 15$ (keeping $10/9$ exact at $r=14$).
- **Closed-form $X_3$ centers (Proposition `prop:r1`):** Replaced the checker citation for the $15$ centers in $[-3,3]^3$ with an explicit case-by-case formula.
- **Clarity & metadata:** Clarified in Table 1's caption that $2^{(r-2)/8}$ is proved in CGLZ Theorem 4.3 only for $r = 8L+2$; quantified the binary-block comparison ($d=2$ at $R=10$) in the Section 1 worked example; pinpointed the thread-locking coordinate obstacle in Open Questions 3--4; cleaned `pdfkeywords` to topical terms only; added `www.transoperability.org` alongside `www.transoperability.com`; removed the previous-version own-DOI line from page 1 and set Previous version (1.0.1) to `10.5281/zenodo.25631552`.

## 1.0.1 (2026-12-25)
- **Proof repair (CRITICAL):** Removed the false "disjoint union of paths" claim in the proof of Theorem 2 (`thm:3d`) and clarified Lemma 1(3) regarding same-layer and selector-to-selector edges; replaced with a layer-index advancement argument proving the exact distance dichotomy $d_G(z_A, x_i) = R$ ($i \in A$) and $R+1$ ($i \notin A$).
- Specified `tid` grouping by subset $A$ in Section 2 and added the inductive interval-separation argument to Lemma 1(3) plus the $a_t$ injectivity note to Lemma 1(1).
- Made the higher-dimensional proof (Theorem 4, `thm:highd`) self-contained by explicitly defining origin steps, selector coordinates, ground-set coordinates, and offset updates, and noted the $D \ge 5, L \ge 2$ verification scope.
- Corrected scaling and center-vertex wording in Proposition 5 (`prop:r1`) and added the explicit center construction for all $D \ge 3$.
- Completed the $M^* = 3$ optimality proof in Remark 3 for all integers $M \ge 2$ via $(1+1/M)^{2M+1} < e^{9/4} < 16 \le M^2$ for $M \ge 4$.
- Clarified abstract wording ("ground-set size up to $d=9$"), Table 1 $r=14$ caption note, and $f(M)$ minimality justification in Theorem 2(3).
- Expanded `README.md` reproduction commands (C99, Python, Lean 4.35.0), regenerated `check_independent_cube_vc.mutations.out` with accurate `rc=1` per block, and updated metadata (`pdfauthor`, topical `pdfkeywords`, `.com · .org`, Concept DOI `10.5281/zenodo.25616553`, previous version `1.0.0`).

## 1.0.0 (2026-12-25)
- Initial release candidate.
- Proved mixed-radix 3D lower bound VC_3(7L) >= 3^L = 2^{(log_2 3/7)r} and >= (10/9) 3^{r/7} for all r >= 14, higher-dimensional extension VC_D(7L) >= 3^{(D-2)L} for D >= 4, and elementary r=1 witness VC_D(1) >= D+1 for D >= 3.
- Verified 12 full-shattering exact-rational geometric BFS instances (up to V=30,473 in 3D and V=14,345 in 4D) via `check_independent_cube_vc.py`.
- Updated `unit_cube_vc.lean` header to state its arithmetic-only scope accurately.

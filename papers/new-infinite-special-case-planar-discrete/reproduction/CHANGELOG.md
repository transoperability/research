# Changelog

## 1.0.4 (December 25, 2026)
- Concept DOI: `10.5281/zenodo.25452978`
- Previous version (v1.0.3): `doi:10.5281/zenodo.25602474`
- **Novelty scope and prior-work attribution (post-release review):**
  - Narrowed the Abstract and Section 2 to state explicitly that the Remark after Theorem 7 of Böröczky–Matolcsi–Ruzsa–Santos–Serra (2020) already implies Conjecture 1 for `H(p,q,r)` with `p,q,r >= 1` of the same parity (since `H(m+2a,m+2b,m+2c) = H(m,m,m)` plus copies of the collinear 3-point sets `{0,u,2u}, {0,v,2v}, {0,w,2w}`) and for `H(p,q,0)` with `p,q in {2} union [4, infinity)`. Changed `"sums of 3-point triangles"` in the Abstract to `"sums of 3-point sets"`.
  - Scoped the new contribution to a single proof covering the whole family including parity-mixed cases and `H(1,1,0)`, part (a) for arbitrary generators, and the equality classification.
  - Corrected the mixed-subdivision conjecture number in Section 2 from `Conjecture 2` to `Conjecture 5` (Conjecture 1.5 in the published numbering) with its parallelogram-count statement `|M_{11}| >= sqrt(tr(A) tr(B))`.
- **Metadata and exposition clarifications (post-release review):**
  - Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on the PDF title page to match the author block record, and corrected the `1.0.3` changelog reference from `Lemma 8` to `Lemma 7`.
  - Added the convex-hull edge-length justification in Section 1 explaining why `H(1,1,0)` and `H(2,1,1)` are not Minkowski sums of 3-point triangles (distinct from collinear 3-point sets).
  - Added the published journal citation for `vHKT2023` (`Proc. Amer. Math. Soc. 153 (2025), 459-466`) and removed `"and stability"` from Section 2.
  - Noted in Table 1's caption that the Lean 4 file is byte-identical to versions 1.0.2 and 1.0.3 and was not re-executed in the 1.0.4 build environment, and stated `"positive integers"` in Theorem 6(c) (Main Theorem, part (c)).
  - Cleaned PDF metadata keywords to topical terms only.
- All mathematical proofs, Python check scripts, and the Lean 4 file remain byte-identical to version 1.0.3.

## 1.0.3 (December 24, 2026)
- Concept DOI: `10.5281/zenodo.25452978`
- Previous version (v1.0.2): `doi:10.5281/zenodo.25548837`
- **Novelty scope and prior-work attribution (post-release review):**
  - Added an explicit statement in the Abstract and Section 2 noting that the diagonal subfamily `H(m,m,m)` appeared as an example in the Remark after Theorem 7 of Böröczky–Matolcsi–Ruzsa–Santos–Serra (2020), and narrowed the novelty claim to the non-equilateral family `(p,q,r)`, the parallelogram case `H(p,q,0)`, part (a) for arbitrary generators, and the equality classification.
  - Replaced internal source theorem labels in Section 2 with printed theorem numbers (Theorems 2, 4, 7, and 8), noted Theorem 8 attribution to Böröczky and Hoffman, softened `"not matching a sum of triangles"` to `"not among the examples listed there"`, and updated the prior-art search note to December 23, 2026 (noting an unverified December 12, 2026 alphaXiv claim).
- **Reference corrections (post-release review):**
  - Corrected `vHKT2023` (`arXiv:2306.13225`) title to *On Ruzsa's discrete Brunn-Minkowski conjecture*.
  - Corrected `BIKM2024` (`arXiv:2404.04486`) author initial to `L. Becker` and title to *Discrete Brunn-Minkowski inequality for subsets of the cube*.
- **Metadata and exposition clarifications (post-release review):**
  - Added `https://www.transoperability.org/` to the title-page author block alongside `https://www.transoperability.com/` (bringing the manuscript into alignment with the 1.0.2 changelog).
  - Cleaned PDF metadata keywords.
  - Adjusted the Abstract description of the inner-layer bound in the two-layer 6-boundary theorem to mention direct grid counts alongside the Nested L-Path Lemma.
  - Clarified `(p,q,r) = (p_1,p_2,p_3)` and `p_3 >= 1` in Theorem 6 Case 1 and its equality argument, and disambiguated `max(xi_i, eta_i, zeta_i)` plus single-point components in Lemma 7.
  - Updated Suite 1 docstring in `verify_unconditional_hexagonal_zonotope_discrete_bm_addendum.py` to describe its combinatorial bounds accurately.
- All theorems, lemmas, proofs, Python check logic, and the Lean 4 file remain unchanged in mathematical content.

## 1.0.2 (December 23, 2026)
- Concept DOI: `10.5281/zenodo.25452978`
- Previous version (v1.0.1): `doi:10.5281/zenodo.25530542`
- **Abstract bound hypothesis (post-release review):**
  - Updated the displayed two-layer 6-boundary bound in the Abstract to state explicitly the required hypothesis (each of `k_u, k_v, k_w` is smaller than the sum of the other two), define `d = k_u + k_v - k_w`, and state the complementary bound `tr(A) <= 2 k_{(1)} k_{(2)}` otherwise.
- **Minor exposition / notation clarifications:**
  - Section 1 ("Why it is beautiful."): added the case condition that each of `k_u, k_v, k_w` is smaller than the sum of the other two.
  - Theorem 6 proof, Case 1: explicitly defined `(p_1, p_2, p_3)` as the multiplicities corresponding to the relabeled directions `k_1 <= k_2 <= k_3`.
- **House metadata and structure:**
  - Added `https://www.transoperability.org/` to the title-page author block, labeled Concept DOI and previous version (v1.0.1) DOI, and updated the date line.
  - Restructured `Open Questions` into the four-part `Settled.`, `Open.`, `Decisive step.`, and `Start here.` format, followed by `Acknowledgments.`, `Use of AI tools.`, and `References`.
  - Added `CITATION.cff` (`type: article`, version `1.0.2`) and wrapped the archive in a single top-level folder `hexagonal-zonotope-discrete-bm-1.0.2/`.
- All theorems, lemmas, proofs, Python scripts, and the Lean 4 file remain unchanged in mathematical content.

## 1.0.1 (December 22, 2026)
- Correction. Version 1.0.0 stated tr(H(p,q,r)) = 2(pq+qr+rp), and hence the main theorem, for arbitrary pairwise non-parallel generators u, v, w. The count is false in general: for u=(1,0), v=(0,1), w=(2,3) and p=q=r=1 the left side is 8 and the right side is 6. The equality statement also fails for that w.
- The main theorem now has three parts: (a) an inequality for arbitrary generators with 2(pq+qr+rp) in place of tr(H(p,q,r)); (b) Conjecture 1 when pqr=0 or w = +-u+-v; (c) the equality cases for w = u + v.
- The equality proof is completed by a new lemma. The hypothesis of the path lemma now allows zero values, as its use requires.
- The title, abstract, scope and open questions are restricted accordingly. Conjecture 1 for H(p,q,r) with other third generators is listed as open.
- New script check_generators.py.

## 1.0.0 (December 18, 2026)
- First version.

# Changelog

## 1.0.3 (2026-12-25)
- Fixed the definition of `supp(o(x,y))` in Section 2 to `union_C intersect_{s in C} s` (matching Kashyap et al., Definition 12, and verifier `supp_mask`), and updated the `o(5,6)` worked example to support `{0,1,4}` (size 3).
- Aligned the header of `lean/TwoRoundColorReduction.lean` with the manuscript's conditional scope (removing residual unconditional classification and old theorem references), updated the independent checker docstring from Lemma 2.6 to Lemma 10, and updated Table 4 to report 731 lines with no `sorry`/`admit`/`axiom` declarations.
- Corrected the abstract comparison from "exceeding Delta+2 by 2 colors" to one input color beyond the Delta+3 palette attained by iterating the one-round step.
- Clarified decoder canonicalization by input color, noted that degree `d <= Delta` strengthens the Delta-regular form of Lemma 10, marked Lemma 3.1 as standalone, clarified Fact 1 attribution scope and half-edge width ordering in Table 2, and unified `pdftitle` to `Pi1.5`.
- Removed non-topical terms from `pdfkeywords` and added `transoperability.org` to the author block.

## 1.0.2 (2026-12-24)
- Replaced Definition 2.1 and decoder prose with exact block semantics (Kashyap et al., Lemma 10) and `run_2round_decoder`.
- Corrected all Kashyap et al. citations (Lemma 10, Lemma 18, Lemma 21, Theorem 1) and Balliu et al. bibliography (arXiv:2612.21181v1 [cs.DC]).
- Separated support size from half-edge width w_he(x -> y) and proved w_he(x -> y) + w_he(y -> x) <= m directly from block semantics.
- Stated Fact 1 and Fact 2 explicitly, aligned w_min(Delta, k, d) with code, and replaced Delta >= 6 and (Delta=5, k=4) proofs with self-contained arithmetic conditioned on Facts 1-2.
- Replaced Delta >= 6 paired-block prose with the classical iterated one-round step (Delta+3 -> Delta+1).
- Updated Lean 4 header comment to match uncompiled status and narrowed theorem scope descriptions.
- Fixed worked example (Delta=4, 8 -> 5), Table 1 caption (k=3; removed duplicate Delta=6 row), and `--mutate` validation (invalid modes exit 2).
- Unified all version labels, filenames, and metadata to 1.0.2.
- Softened Rajic Zenodo 25529668 priority wording (full text unavailable, HTTP 403).

## 1.0.1 (2026-12-23)
- Typesetting adjustments, acknowledgments, and metadata updates.

## 1.0.0 (2026-12-23)
- Initial release with explicit Pi_1.5 tables for Delta=4,5 and dual Python/C99 verifiers.

# Changelog

## 1.0.1 — 2026-12-25
- Reframed priority statement in Abstract, Section 1, and Section 7 to cite the 8 December 2026 public Lean 4 record (`the-omega-institute/trureturing`, issues #41764 and #41828) and present Theorem 1 as an independent topological proof.
- Corrected C verifier coverage claims in Abstract, Section 6, and Table 1: `raw/verify_necklace_walks.c` checks the 2,796 `k=2` canonical necklaces (`n <= 14`) only; rows `(3,8)` and `(4,8)` are checked in Python only.
- Corrected the citation location of the continuous-intuition discussion in `arXiv:2612.09956v1` from Section 4.7 to Section 6.4, and split Question 4.11 into parts (a) and (b) noting the reported counterexample for part (a) (unverified here).
- Clarified quantifier order in Corollary 1 (EF1 vertex along the fixed walk depends on the valuation `v`).
- Fixed Example 1 step description: steps 1–5 flip pairs of `a`-beads and step 6 flips the two `b`-beads (positions 7 and 8).
- Fixed Theorem 3(2) Colour `b` proof sentence: for odd `k`, the right endpoint's only neighbor (last bead of `c_k^4`) is in `B`, so flipping it alone adds `+1`.
- Tightened the description of `raw/NecklaceWalksProof.lean` in Section 6 to match its exact Lean scope.
- Added classical citations (Hobby–Rice 1965, Goldberg–West 1985, Alon–West 1986), updated `pdfkeywords` to topic terms, added dual site URLs, and removed `\nolinkurl` on the DOI line.

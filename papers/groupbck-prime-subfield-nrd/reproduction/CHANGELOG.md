## Version 1.0.0 (December 25, 2026 — citation & Lean proof revision)
- Added exact arXiv titles for `BGP26a` (*The Reach of Abelian Covers in Hypergraphs*, `arXiv:2609.36761`) and `BGP26b` (*Separating Non-redundancy and Chain Length*, `arXiv:2609.17914`) and aligned the Section 1 citation sentence.
- Fixed the proof script of `thm11_odd_prime_affine_tuple_valid` in `verification/BrakensiekEtAlCspLdcTheory.lean` to match its parenthesized conjunction goal `A ∧ (B ∨ C)` via `constructor` (previously `left` was applied directly to the `∧` goal; Lean CLI is not installed in the current build environment, so compilation awaits downstream Lean 4.35 verification).
- Added an Acknowledgments section and the standard AI-use disclosure sentence.

# Changelog

## Version 1.0.0 (2026-12-25)

- Initial release of the remark-level note extending Brakensiek–Guruswami (STOC 2025, `arXiv:2411.03451`, Theorem 7.13) to $\mathrm{GroupBCK}_{\mathbb{F}_p^r}$ ($r \ge 2$).
- Explicitly credits all seven authors of `arXiv:2610.38664v1` (Brakensiek first) and distinguishes the $r \ge 2$ extension from prior prime-order bounds.
- Includes explicit chain-decomposition remark for multiple forbidden tuples citing Dvir–Shpilka (2005/2007) and Goldreich–Karloff–Schulman–Trevisan (2002/2006).
- Discloses verification scope honestly (hand proofs for main bounds; Python checkers verified dual-mode; Lean file renamed to `BrakensiekEtAlCspLdcTheory.lean`, `thm11` parenthesized, not re-compiled due to absent Lean CLI).

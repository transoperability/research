# Changelog

## 1.0.1 (2027-01-01)

Post-release review revision of 1.0.0 (`doi:10.5281/zenodo.25422449`):

- **Verification scope alignment (Abstract, Section 4, Table 1):** Clarified that Suites 4 and 5 evaluate the tree-sum and closed-form expressions from exactly computed branch invariants rather than constructing `B_2` directly; stated that universal theorems rest on the written proofs. Updated Table 1 Suite 1 gap cell from `---` to `0` and noted `divmod` usage.
- **Theorem 1 proof completion:** Explicitly justified `(a + y + qy) - u >= F(B) + 1 > F(B)` so `(a + y + qy) - u` lies in `B`; grounded bijectivity in containment plus equal cardinality; added `b' >= b` by minimality of `b` in `C` modulo `x`; replaced the cited gap-additivity sentence with a self-contained block-separability proof; added `doi:10.5281/zenodo.25422408` to reference `[4]`.
- **Theorem 2 and framing precision:** Clarified that branch Apery sets and invariants (not the semigroups `C_t` themselves) scale from `C_0`; stated `C_t = <x, Y_t B_0>` explicitly, handled `x | g`, added the cardinality equality and gap-scaling derivation, and replaced "pivot-free minimal representation" with "pivot-free representation".
- **Threshold separation at `y = M_B(u)` (Remark, Suite 6):** Proved that the Apery-set bijection (and hence the `M` and `F` recursions) still holds at `y = M_B(u)`, and added the verified counterexample `B = <4,3,5>`, `x = 7`, `y = 6` (`M_B1 = 96`, `M_lb = 146`, `M_env* = 167`, `gap = 21 != 0`).
- **Verifier hardening:** Corrected the Suite 1 comment `(2, 31) -> M_2 = 337, F_2 = 325`, added fail-closed CLI flag handling (exit code `2`), and added Suite 6.
- **Formatting and metadata:** Switched page layout to A4 (4 pages), standardized the 4-line author block, ordered topic keywords ahead of house keywords, updated figure caption, and removed deprecated link macros.

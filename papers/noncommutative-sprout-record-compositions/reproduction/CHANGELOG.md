# Changelog

## 1.0.1 (25 December 2026)

- Must-fix 1 (CRITICAL attribution): Added citation to Chen, Mogielnicki, and Ono, *Record compositions of alternating permutations and noncommutative symmetric functions* (`arXiv:2607.12873`, 2026) in the bibliography (`CMO2026`). Updated Abstract, Section 1 positioning, Theorem 1–2 headings, and Section 7 "Settled" to attribute the record-composition refinement, canonical lift, global $S$-/$R$-integrality, and $n \ge 4$ non-positivity to `CMO2026` (restated here in right-multiplicative ODE form as Theorems 1–2), repositioning **Theorems 3–7** as the new contributions.
- Must-fix 2 (Title metadata): Unified manuscript title and PDF `Title` metadata preserving `S-/R-` and scoping to `Four Closed-Form Families for [h_lambda] (2n)! A_n`.
- Must-fix 3 (Proof completeness): Added explicit `proof` environments for Theorems 3 and 4 documenting the finite exact computations checked by the bundled Python and C99 verifiers (Section 6).
- Must-fix 4 ($a_n$ offset & Euler polynomial definition): Corrected the reduced row sum listing to $a_0 = a_1 = 1, a_2 = 2, a_3 = 7, a_4 = 41, a_5 = 376, a_6 = 5033, a_7 = 92821, a_8 = 2257166, \dots$ and explicitly defined $E_m(x)$ as the $m$-th Euler polynomial in $a_n = (-1)^n E_{2n}(\zeta_6)$.
- Recommended 4: Removed the trailing debug `print(rc(...))` lines from `code/check_record_compositions.py`.
- Metadata hygiene: Updated Page 1 author URLs (`b2agi.com`, `transoperability.com`, `transoperability.org`), Concept DOI (`10.5281/zenodo.25558627`), previous public version DOI (`10.5281/zenodo.25558628`), and removed organization labels from PDF `Keywords` and `CITATION.cff`.
- Both main Python verifiers, both C99 verifiers, and both Lean 4 files are byte-identical to v1.0.0.

## 1.0.0 (23 December 2026)

- Initial release building on Amdeberhan, Shareshian, and Stanley (arXiv:2605.27828v1).
- Theorem 1: record-composition refinement of Theorem 3.2 in Sym via a right-multiplicative ODE in Psi_k, plus the explicit n=4 failure of S- and R-positivity.
- Theorems 2-4: unconditional global S- and R-integrality for all n >= 1, sharp n=8 phase transition for noncommutative 4^(n-l(beta)) divisibility, and n=4 obstruction for the Phi-lift.
- Theorems 5-7: universal commutative 4^(n-l(lambda)) divisibility with exact mod-2 congruence and sixth-root-of-unity generating function, plus four unconditional closed-form families (2-column, single-3, two-3, and single-4).

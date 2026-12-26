# Changelog

## Version 1.0.4 (2026-12-24)

- Split the combined `Osborne2025` bibliography entry into two distinct entries: `Osborne2025Note` (conjecture note URL only, no DOI) and `Osborne2025Book` (*Models in Political Economy: Collective Choice, Voting, Elections, Bargaining, and Rebellion*, Open Book Publishers, 2025, `doi:10.11647/OBP.0490`, Props. 10.3--10.4 for n = 2, 3).
- No mathematical statements, proofs, verification scripts, or Lean files changed relative to v1.0.3.

## 1.0.3 — December 24, 2026

Post-release review revision addressing all mathematical, citation, and packaging items:

- **Incentive & backward-induction completion (Cases 1A, 1B, 2D):** Strengthened Case 1A and Case 1B to show every optimal reply by $P_3$ forces $P_2$ to lose (Case 1B gives $P_3$ maximal payoff $1$); closed Case 2D backward induction explicitly after the $P_4$ deviation.
- **Abstract & Case 1C:** Corrected Abstract scope ("refuted the strong (uniqueness) form at $n = 4$ and the weak (existence) form at $n = 5$"); fixed the Case 1C broken sentence ("entering at $1/2 - \varepsilon$ and tying for first (payoff $1/2 > 0$)").
- **Citations:** Fixed exact title of Jung (2026-12-20, `doi:10.5281/zenodo.25425143`); split Osborne (2025) into the conjecture note URL and *Models in Political Economy* (`doi:10.11647/OBP.0490`); added full master's thesis citation and handle for de Vries (2015).
- **Clarity & packaging:** Defined slot notation $(s_1, s_2)$ in Section 4; clarified "zero float literals, zero `/` operators, zero `assert`" in Section 5; added CLI argument whitelisting to both Python verifiers (unknown flags exit with code 2); fixed duplicate website line in author block and updated page count to 7 pages in `README.md`/`RUN_RECORD.md`; added concept DOI `10.5281/zenodo.25551860` to `CITATION.cff`, `n = 6` note to Open Questions, and Dagaev/de Vries acknowledgment.
- **Top-level folder:** Renamed package directory to public slug `osborne-uniform-four-five_1.0.3-rc1/`.

## 1.0.2 (2026-12-23)

- Pre-flight citation correction: updated `Dagaev2026` (`arXiv:2611.10591v1`, November 7, 2026) to print its exact canonical title, *"Sequential Candidate Entry: A Counterexample to the Osborne--Kats Conjecture."*
- Bibliographic cleanup: corrected author initial for `deVries2015` (J.-P. de Vries) and tightened `Osborne2025` citation wording (as cited in Correa and Osborne 2026).
- All proofs, equations, and verification scripts under `verification/` are unchanged from `1.0.1-rc1`.

1.0.1 (2026-12-23)

- Repaired Case 1B (`b in [1/6, 1/2)`): replaced the unsupported outright-win assertion with the full 0/1/2-entrant enumeration after `c(b) = (7-6b)/8`, showing that `P_2` strictly loses and `P_3` earns at least `1/3` in every SPE continuation (noting the exact `(0,5)` feasibility threshold `b >= 9/34` and `v(1/2) >= 1-c` for `b <= 5/26`).
- Repaired Case 2D (`a in [1/4, 1/2)`): added the `P_5 = OUT` continuum deviation argument (`P_4` deviates to `y + eps` in `(0,3)`, and to `w = s` or `y + eps` in `(0,4)`); reframed `B6_PROBE` (`a = 1/3`) as an illustration rather than a continuum proof.
- Corrected continuation citations and omissions: cited the proof of Correa–Osborne Proposition 3 for the unique continuation after `P_1 = m`, cited Proposition 1 plus uniqueness for existence at `n = 5`, added the explicit Case 1C no-entry line (`P_5` wins outright at `1/2 + eps`), and added the one-line Case 2C `z = 1/2 + a` uniqueness derivation.
- Added self-prior attribution for `n = 4` uniqueness: cited Jung (2026-12-20, `doi:10.5281/zenodo.25425143`) and reframed Theorem 3 as an elementary uniform re-proof.
- Clarified Lean 4 companion scope (arithmetic inequality lemmas only), added a density-ratio bridge note in Open Questions (`b in [9/34, 5/16]`), and updated references (Dagaev `arXiv:2611.10591`, de Vries 2015, Osborne 2025).
- Verification scripts under `verification/` were left unchanged; prior SHA-256 hashes and dual-mode exact-rational outputs remain identical.

1.0.0 (2026-12-23)

- Initial release of the manuscript on Osborne's sequential-entry conjecture for four and five players under the uniform distribution $U[0, 1]$.
- Explicitly credits AFTD OP-3782 (December 18, 2026) as the prior proof and machine verification of the five-player strong form; frames the five-player proof here as an independent second proof using parametric Fourier–Motzkin tie-pattern certificates.
- Includes complete payoff-rule reduction and non-median same-point tie exclusion lemma (`Lemma 1`), universal $n$-player peripheral exclusion (`Proposition 2`), uniqueness for $\Gamma(U[0,1], 4)$ built on Correa and Osborne's Proposition 3 (`Theorem 3`), and independent strong-form proof for $\Gamma(U[0,1], 5)$ (`Theorem 4`).
- Clearly separates machine-checked rational inequalities and Fourier–Motzkin certificates (pure-rational Python and float-free ISO C99) from hand-argued backward-induction equilibrium reasoning.

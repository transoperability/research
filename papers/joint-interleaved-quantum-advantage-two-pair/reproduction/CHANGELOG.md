# Changelog

## 1.0.2 (January 2, 2027)
### Fixed
- **Concept DOI typo:** Corrected the missing digit in the concept DOI to `10.5281/zenodo.25871180` in `README.md`, `CHANGELOG.md`, and `CITATION.cff` (post-release review of `1.0.1`, DOI `10.5281/zenodo.25873696`).
- **Theorem 3 display constant:** Removed the stale `8483/10000` constant in the Theorem 3 display equation so it matches the rest of the paper.
### Changed
- **Binary-separation lower bound strengthened:** Upgraded the certified `AND` binary-separation lower bound in the worked example, Section 1, Theorem 3 (display and proof), and Table 2 to `848646/1000000` (`approx. 0.848646`) using witness `q_0 = 104463/125000` and exact rational square comparisons (`min{q_1^2, 1-(1-q_0)q_1, 1-(1-q_0)^2} > 530403976311001/625000000000000`).
- **Metadata:** Added prior public version `1.0.1` (`10.5281/zenodo.25873696`) to `README.md` and `CITATION.cff`; disambiguated the superseded initial `1.0.0-rc` heading in `CHANGELOG.md`.

## 1.0.1-rc1 (January 2, 2027)

- Addressed items from post-release review of `1.0.0` (DOI `10.5281/zenodo.25871181`, concept DOI `10.5281/zenodo.25871180`):
  - Clarified certification scope in the abstract: the integer certificates are exact for the `137`-parameter Schur encoding of `T x T` derived in Section 3, with the encoding data (orbit evaluations, comb nullspaces, and the PPT permutation) derived in the text and embedded as exact integer constants in the verifiers.
  - Added the dual slack encoding convention (`check_blocks_pd(vec, is_dual=True)`, `M' = 2M''`) in Section 5.
  - Expanded the three compressed steps in the proof of Theorems 1 and 2: orthogonal sign conjugation preserving comb equations and orbit evaluations in Lemma 1, the `(e, t_2)` symmetrization and `u_max(s)` splitting derivation, and the exact proof via `q_1(s) = 1 - 2 g(s)^2` that `q_1(s)` is strictly decreasing on `s >= (3q_0 - 1)/4` in regime II.
  - Upgraded the certified binary-separation lower bound for `AND` in the worked example, Section 1, Theorem 3, and Table 2 from `8483/10000` (`q_0 = 8355/10000`) to `8486/10000` (`q_0 = 8357/10000`, numerical value approx. `0.848643`) with exact rational square comparisons.
  - Renamed `thm_20_or_certified_four_tier_chain` to `thm_20_or_certified_three_tier_chain` (and its `#print axioms` line) in `verify_comin_2612_50285_causal_switch.lean`.
  - Fixed a comment typo (`118*sqrt(114)` -> `136*sqrt(114)`) in `verify_comin_2612_50285_causal_switch.py`; executable checks and C99 verifier are unchanged.
  - Removed the page-1 own-DOI banner and top-level `CITATION.cff` `doi:` field for this release candidate; retained concept and prior public version DOIs under `identifiers:`.

## 1.0.0 (January 2, 2027)

- Addressed seven items from post-release review of `1.0.0`:
  - `OR` theorem (Theorem 4), Section 1 summary, abstract, and Key idea updated from "four-tier" to **three certified tiers** (`Par <= Seq` replaces the unproved strict inequality `Par < 8314/10000`, with numerical `Par` vs `Seq` explicitly labeled uncertified).
  - `AND` theorem (Theorem 3) and Section 1 summary updated to `8483/10000 < s_2^{bin-sep} <= s_2^{all-sep}`, adding the explicit definition of `s_2^{bin-sep}` and the derivation from Theorem 2 at `q0 = 0.8355`.
  - Section 4 separate-block reduction rewritten so `Seq` membership is preserved by swapping second-pair slots and bringing each component to `(A1, B1, A2, B2)` before `(O_1 x O_2) rtimes Z_2^conj` averaging.
  - Corrected the source citation from "Open Question 2, Section 9" to "the open question (*Beyond parity*, Section 8)" of `arXiv:2612.50285v1`.
  - Replaced "collapse" with plain wording ("equality" / "reduces exactly") in Key idea and Proposition 1.
- Verifier scripts (`verify_comin_2612_50285_causal_switch.py`, `.c`, `.lean`) unchanged from `1.0.0`.

## 1.0.0-rc (January 2, 2027, superseded before release)

- Initial release candidate resolving Open Question 2 of Carlo Comin, *Causal-Switch Quantum Automata and an Exact Parity Law* (`arXiv:2612.50285v1`, `quant-ph; cs.FL`, December 31, 2026).
- Exact octahedral (`O_h`) closed-form single-pair optima `p* = (109 + 2*sqrt(114))/150` and `p*_fix = (620 + 12*sqrt(53))/841`, three-regime ROC frontier for `q0 in [0, 1]`, and rational `(O x O) rtimes Z_2^conj` Schur reduction for two pairs (`137` parameters).
- Eight pure-integer Bareiss-Sylvester primal-dual certificates proving strict joint-over-separate advantage for `AND` and a four-tier strict hierarchy (including cross-block interleaving) for `OR`.
- Independent pure Python 3 (`sys` only) and strict ISO C99 verifiers included at archive top level; Lean 4 certificate skeleton included (not compiled on the packaging host because no Lean 4 toolchain is installed).
- Clearly distinguishes numerical SDP observations from exact integer certificates, documents the prior numerical bound of Araujo et al. (2015), and states the `quant-ph; cs.FL` subject order.

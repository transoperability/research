# Conflict-Cover Masking Dichotomy & Exact Subset-MILP Recovery (`v2`, 2026-11-28)

**Target Card:** `LINGUA-cognate-correspondence-regularity`
**Primary Source:** F. Blum & J.-M. List, *"Using Correspondence Patterns to Identify Irregular Words in Cognate sets Through Leave-One-Out Validation"*, `arXiv:2602.02221v1 [cs.CL]` (2026-02-02), §3.2–3.3, §4.2, §5 Limitations (`inputs/2602.02221v1.txt`).
**Supersedes:** `lingua_copar_proof.md` (adds per-declaration Lean axiom log `certificates/lean_axioms.log` and corrects Table-2 empirical contamination wording per independent audit).

---

## 1. Exact Mathematical Formulation of LOO Masking (`C1 FORMALIZED`)

In `CoPaR` (`arXiv:2602.02221v1` §3.2), an alignment of $M$ sites across $N$ doculects assigns each cognate set geometric-mean recurrence $\operatorname{Reg}(C) = \bigl(\prod_{s=0}^{M-1} r(s)\bigr)^{1/M}$. When word forms in $D \subseteq \{0, \dots, N-1\}$ are masked (`/ø/`), site $s$ becomes compatible with a regular correspondence pattern $P_s$ from dictionary $\mathcal{P}$ **if and only if** $D$ contains every conflicting doculect $E(s, P_s) = \{\ell \mid \operatorname{obs}_s(\ell) \text{ disagrees with } P_s(\ell)\}$ (`mask_compat_iff_cover` in Lean 4).

Four results are formalized across 8 theorems in pure Lean 4.35.0 (`CoPaRLooMasking.lean`, `Init` only, `0` `sorryAx`; every individual theorem verified to depend exclusively on `[propext, Quot.sound]` in `certificates/lean_axioms.log`):
1. `mask_compat_iff_cover`: exact compatibility iff conflict-set covering.
2. `loo_succeeds_if_at_most_one_conflict`, `loo_fails_on_two_conflicts`, `dict_loo_completely_blind`: single-word `LOO` fails identically across all $N$ words whenever $\ge 2$ doculects conflict with every dictionary pattern.
3. `pair_drop_restores_two_conflicts`, `multi_site_hitting_set_iff`: multi-site alignment restoration is exact Binary Set-Cover / Minimum Irregularity Hitting-Set selection.
4. `symObs_loo_blind`, `symObs_two_disjoint_2covers`: symmetric column `[1,1,2,2]` produces `LOO` blindness plus disjoint optimal pair covers `{0,1}` and `{2,3}`.

---

## 2. Table-2 Wordlist Calibration, Subset-MILP Recovery, & Measured Recurrence Dilution (`C2 WITNESS_VERIFIED`)

In `verify_lingua_copar_v2.py`, across a `200`-concept `N = 10` `CVCV` corpus with `0..2` regular daughter mergers per language and `40/200` corrupted cognate sets:
- **`k=1` calibration:** Both `LOO` and Exact Subset-MILP achieve **`100%` (`40/40`)** detection accuracy (`== 1.0`).
- **`k=2` same-site irregularity masking:** `1`-word `LOO` achieves **`0.0%` (`0/40`)** any regularity gain and **`0.0%`** exact pair recovery, whereas Exact Subset-MILP achieves **`100.0%` (`40/40`)** exact pair recovery (`== 1.0`, `0` ties).
- **`k=2` disjoint-site irregularity:** `1`-word `LOO` identifies one member in `40/40` (`0.0%` exact pair recovery), whereas Exact Subset-MILP achieves **`77.5%` (`31/40`)** exact pair recovery (`== 0.775`, remaining `9/40` accidental single-drop merger coincidences).
- **Noise + Language-Count Sweep (`N in {5, 10, 15}`, nominal background noise `bg_noise in {0.0, 0.1, 0.2}`):** Under `0.0` background noise, exact MILP holds **`100%`** across `N = 5, 10, 15` (measured `mean_site_recurrence` `62.337 -> 62.343 -> 61.846`). Under `0.1` nominal background segment noise, measured `mean_site_recurrence` drops monotonically from **`22.73` (`N=5`) -> `9.25` (`N=10`) -> `3.771` (`3.77` rounded, `N=15`)** (`~2.46x` factor per 5 doculects, corresponding to effective per-doculect contamination $p_{\text{eff}} \approx 0.165$ due to multi-phoneme segment substitution), reducing raw-column MILP recovery (`52% -> 12% -> 0%`) and isolating why clique-imputed partial patterns (`CoPaR` cliques) are necessary alongside subset MILP when corpus noise is nonzero.

# Conflict-Cover Masking Dichotomy & Exact Subset-MILP Recovery for CoPaR Irregular Cognate Detection

**Target Card:** `LINGUA-cognate-correspondence-regularity`
**Primary Source:** F. Blum & J.-M. List, *"Using Correspondence Patterns to Identify Irregular Words in Cognate sets Through Leave-One-Out Validation"*, `arXiv:2602.02221v1 [cs.CL]` (2026-02-02), §3.2–3.3 & §5 Limitations.

---

## 1. Exact Mathematical Formulation of LOO Masking

In `CoPaR` (`arXiv:2602.02221v1` §3.2), an alignment of $M$ sites across $N$ doculects assigns each cognate set geometric-mean recurrence $\operatorname{Reg}(C) = \bigl(\prod_{s=0}^{M-1} r(s)\bigr)^{1/M}$. When word forms in $D \subseteq \{0, \dots, N-1\}$ are masked (`/ø/`), site $s$ becomes compatible with a regular correspondence pattern $P_s$ from dictionary $\mathcal{P}$ **if and only if** $D$ contains every conflicting doculect $E(s, P_s) = \{\ell \mid \operatorname{obs}_s(\ell) \text{ disagrees with } P_s(\ell)\}$ (`mask_compat_iff_cover` in Lean 4).

This yields four exact results formalized in pure Lean 4.35.0 (`CoPaRLooMasking.lean`, zero Mathlib, zero external axioms `0` `sorryAx`):
1. **Single-Word LOO Completeness & Masking Barrier (`loo_succeeds_if_at_most_one_conflict`, `loo_fails_on_two_conflicts`, `dict_loo_completely_blind`):**
   Single-word leave-one-out (`|D| = 1`) succeeds at site $s$ iff $|E(s, P_s)| \le 1$. Whenever two distinct doculects $\ell_1 \neq \ell_2$ conflict with every regular dictionary pattern at site $s$, **every** single-word drop achieves zero compatibility gain (`0/N` detection), whereas `pair_drop_restores_two_conflicts` restores compatibility cleanly.
2. **Exact Minimum Irregularity Hitting-Set Equivalence (`multi_site_hitting_set_iff`):**
   Restoring all $M$ alignment sites simultaneously is exact Binary Set-Cover / Minimum Irregularity Hitting-Set selection: choose one regular pattern $P_s$ ($r(P_s) \ge \tau$) per site $s$ and minimal doculect drop set $D$ minimizing $|D| \cdot 1000 - \sum_s \ln r(P_s)$ subject to $E(s, P_s) \subseteq D$.
3. **Symmetric Tie Non-Identifiability (`symObs_loo_blind`, `symObs_two_disjoint_2covers`):**
   Even exact minimum-$k$ solvers encounter inherent symmetric ambiguity when disjoint equal-size conflict sets yield equal pattern recurrence (`[1,1,2,2]` admits both `{2,3}` and `{0,1}`).

---

## 2. Faithful Table 2 Wordlist Calibration, Subset-MILP Recovery, & Exponential `(1-p)^N` Pattern Dilution

In `verify_lingua_copar_v1.py`, across a `200`-concept `N = 10` `CVCV` corpus with `0..2` regular daughter mergers per language and `40/200` corrupted cognate sets:
- **`k=1` calibration:** Both `LOO` and Exact Subset-MILP achieve **`100%` (`40/40`)** detection accuracy.
- **`k=2` same-site irregularity masking:** `1`-word `LOO` achieves **`0.0%` (`0/40`)** any regularity gain and **`0.0%`** exact pair recovery, whereas Exact Subset-MILP achieves **`100.0%` (`40/40`)** exact pair recovery (`0` ties).
- **`k=2` disjoint-site irregularity:** `1`-word `LOO` identifies one member in `40/40` but achieves `0.0%` exact pair recovery (structural 1-drop cap), whereas Exact Subset-MILP achieves **`77.5%` (`31/40`)** exact pair recovery (the remaining `9/40` occur when single-site perturbations accidentally merge into another existing `cnt >= 2` corpus correspondence pattern, requiring only 1 drop).
- **Noise + Language-Count Sweep (`N in {5, 10, 15}`, background noise `0..20%`):** With `0%` background noise, exact MILP holds **`100%`** across `N = 5, 10, 15`. Under `10%` background segment noise, mean clean-site recurrence drops monotonically from **`22.73` (`N=5`) -> `9.25` (`N=10`) -> `3.77` (`N=15`)** as exact pattern-dictionary preservation decays exponentially via $(1-p)^N$, reducing raw-column MILP recovery (`52% -> 12% -> 0%`) and isolating precisely why clique-imputed partial patterns (`CoPaR` cliques) are necessary alongside subset MILP when corpus noise is nonzero.

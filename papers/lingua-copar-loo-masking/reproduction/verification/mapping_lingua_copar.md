# Mapping: LINGUA_COPAR_LOO_MASKING C1 <-> CoPaRLooMasking.lean

STATUS: COMPLETE

- **Claim `C1` statement:** Exact combinatorial characterization of `CoPaR` correspondence-pattern regularity restoration under segment deletion:
  1. Subset deletion `drop` renders an alignment site `obs` compatible with pattern `pat` iff `drop` covers every conflicting language `l` where `obs l` disagrees with `pat l` (`mask_compat_iff_cover`);
  2. Single-word LOO (`singletonDrop w`) succeeds iff conflicts lie in `{w}` (`loo_succeeds_if_at_most_one_conflict`), and **fails unconditionally across every single deletion** whenever two distinct languages conflict with every candidate pattern in a dictionary (`loo_fails_on_two_conflicts`, `dict_loo_completely_blind`), proving Blum & List (`arXiv:2602.02221v1` §5 Limitations);
  3. Across an alignment of `M` sites, restoring full pattern regularity is equivalent to hitting every site's chosen regular pattern conflict set simultaneously (`multi_site_hitting_set_iff`, `pair_drop_restores_two_conflicts`);
  4. Symmetric multi-pattern ties (`symObs_loo_blind`, `symObs_two_disjoint_2covers`) exhibit exact combinatorial non-identifiability where LOO sees zero gain on all single words while two disjoint cardinality-2 subsets `{0,1}` and `{2,3}` equally restore full regularity.
- **Lean formalization (`verification/CoPaRLooMasking.lean`):** Pure Lean 4.35.0 (`Init` only; zero external axioms, zero `sorryAx`; uses `[propext, Quot.sound]` / standard `decide` axioms).
- **Scope:** Covers the exact combinatorial masking dichotomy, hitting-set equivalence, and tie obstruction (`C1`). Empirical corpus evaluation on the simulated Blum–List Table 2 10-language `CVCV` corpus comparing single-word LOO against `scipy.optimize.milp` minimum-cardinality hitting-set recovery (`C2`) is verified in `verification/verify_lingua_copar_v1.py`.

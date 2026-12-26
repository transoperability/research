# Mapping: arXiv:2609.00736v1 <-> MetaphysicaModalities.lean & meta_witnesses.json

- **Source:** L. Pacheco, *"Modalities in non-classical variations of S4"*, `arXiv:2609.00736v1` (2026-09-01).
- **Syntax & Semantics (`Def 3–5`, Axioms `K, 4, T, N_◇, FS, DP, RV, GD`):**
  - `BFrame n`: Finite `n`-world frame with preorders `pre` ($\preceq$) and `sq` ($\sqsubseteq$), upset `bot` ($W^\bot$ closed under $\preceq$ and $\sqsubseteq$), satisfying backward confluence (`HasBC`) and optionally `HasFC` (IS4), `HasLL`/`HasDC` (GS4^c), plus `HasNBot` (semantic validity of axiom $N_\Diamond$: contrapositively if all `sq` successors are in `bot` then `w ∈ bot` — matched by `evalForm` on `bot`: `evalForm_N_dia` in `MetaphysicaModalities.lean`; note: superseded by `verification/mapping_metaphysica_v3.md`).
  - `CS4` Hilbert system (`CS4Prf`), `IS4` (`IS4Prf`), `GS4^c` (`GS4cPrf`): soundness proved for `BFrame` (`cs4_sound`, `is4_sound`, `gs4c_sound`) via `Prop` truth sets `eval`.
- **Exact Modality Theorems in `MetaphysicaModalities.lean` (`#print axioms`, 0 `sorryAx`):**
  1. `CS4 {□, ◇} = 7`: `cs4_bd_upper_7` (`≤ 7`) + `cs4_bd_lower_7` (`≥ 7`, 4 models in `meta_witnesses.json["cs4_bd"]`).
  2. `CS4 {¬, □} = 31`: `cs4_nb_upper_31` (`≤ 31`, via new identities `cs4_nbnnb` and `cs4_bnbnbnb`) + `cs4_nb_lower_31` (`≥ 31`, 8 `Fin 3` models in `meta_witnesses.json["cs4_nb"]`).
  3. `IS4 {¬, ◇} = 24`: `is4_nd_upper_24` (`≤ 24`, via new identities `is4_ndnn` and `is4_dnnd`) + `is4_nd_lower_24` (`≥ 24`, 4 `Fin 4` models in `meta_witnesses.json["is4_nd"]`).
  4. `GS4^c {¬, □, ◇} = 35`: `gs4c_upper_35` (`≤ 35`, closing Pacheco Theorem 18 `≤ 105` by 3× via `is4_dnb`, `is4_dbdnd`, `is4_bdndb`, and rescuing `Lemma 15` under $W^\bot \neq \emptyset$ via `DownOutsideBot`) + `gs4c_lower_35` (`≥ 35`, 6 `Fin 3` models in `meta_witnesses.json["gs4c"]`).

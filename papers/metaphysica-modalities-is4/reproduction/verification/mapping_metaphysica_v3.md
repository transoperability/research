# Mapping: arXiv:2609.00736v1 <-> MetaphysicaModalities.lean

STATUS: COMPLETE

- **Source:** L. Pacheco, *"Modalities in non-classical variations of S4"*, `arXiv:2609.00736v1` (2026-09-01).
- **1-to-1 Frame & Semantics Correspondence (`Def 3–5` & Hilbert Axioms):**

| Paper Concept (`2609.00736v1`) | Lean Definition (`MetaphysicaModalities.lean`) | Exact Match Status |
|---|---|---|
| Birelational frame $\langle W, \preceq, \sqsubseteq, W^\bot \rangle$ with preorders $\preceq,\sqsubseteq$, upset $W^\bot$, backward confluence (Def 3, 5) | `BirelFrame W` (`pre_refl`, `pre_trans`, `sq_refl`, `sq_trans`, `back_conf`, `bot_pre`, `bot_sq`) | Exact 1-to-1 |
| Forcing $w \models \neg\varphi$ ($\forall v \succeq w, v \models \varphi \implies v \in W^\bot$) | `semNeg F S w` | Exact 1-to-1 |
| Forcing $w \models \Box\varphi$ ($\forall v \succeq w, \forall u (v \sqsubseteq u \implies u \models \varphi)$) | `semBox F S w` | Exact 1-to-1 |
| Forcing $w \models \Diamond\varphi$ ($\forall v \succeq w, \exists u (v \sqsubseteq u \land u \models \varphi)$) | `semDia F S w` | Exact 1-to-1 |
| Valuation persistence + $\bot$-explosiveness (`W^\bot \subseteq V(P)`) | `IsPreUp F P`, `HasBot F P` | Exact 1-to-1 |
| `IS4`-frame: `CS4`-frame + forward confluence + $\mathsf{N_\Diamond}$ (`⊢ ¬◇⊥`) | `IS4Frame W` (`fwd_conf`, `nd_valid`) — note: `IS4Frame.nd_valid` is not listed as a separate frame clause in Def 5, but equals semantic validity of axiom $\mathsf{N_\Diamond}$ (`⊢ ¬◇⊥`), which holds in every `IS4`-model by Theorem 3 | Semantically equivalent |
| `GS4^c`-frame: `IS4`-frame + local linearity + downward confluence (Def 5) | `GS4cFrame W` (`loc_lin`, `down_conf`) | Exact 1-to-1 |

- **Machine-Checked Bounds in `MetaphysicaModalities.lean` (`#print axioms`, 0 `sorryAx`):**
  1. `CS4 {□, ◇} = 7`: `cs4_bd_upper_7` (`≤ 7`) + `cs4_bd_lower_7` (`≥ 7`, 4 `Fin 3` models; formal confirmation in `CS4` of Pacheco `Lemma 5` / `Theorem 18` proof + Parry 1939 classical lower bound).
  2. `CS4 {¬, □} = 31`: `cs4_nb_upper_31` (`≤ 31`, via `cs4_nbnnb` and `cs4_bnbnbnb`) + `cs4_nb_lower_31` (`≥ 31`, 8 `Fin 3` models).
  3. `IS4 {¬, ◇} = 24`: `is4_nd_upper_24` (`≤ 24`, via `is4_ndnn` and `is4_dnnd`) + `is4_nd_lower_24` (`≥ 24`, 4 `Fin 4` models).
  4. `GS4^c {¬, □, ◇} = 35`: `gs4c_upper_35` (`≤ 35`, strengthening Pacheco `Theorem 18` `≤ 105` by 3× via `is4_dnb`, `is4_dbdnd`, `is4_bdndb`, using invariant `DownOutsideBot`) + `gs4c_lower_35` (`≥ 35`, 6 `Fin 3` models).

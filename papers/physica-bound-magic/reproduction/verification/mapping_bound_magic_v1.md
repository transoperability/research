# Mapping v1: `Kitzinger-Eisert-Kunjwal (arXiv:2611.34872v1)` <-> `PHYSICA_BOUND_MAGIC`

STATUS: COMPLETE

- **Source:** Jonas Kitzinger, Jens Eisert, Ravi Kunjwal, *"Bound magic in multi-qubit systems"*, `arXiv:2611.34872v1` (2026-11-25) — `Proposition 1`, `Eq. (13)-(16)`, `Conjecture 4`, and `Discussion`.
- **Model Correspondence:**
  - `2`-qubit Pauli group operators `P_a = P_{a0} tensor P_{a1}` (`a = 0..15`, `15` traceless Paulis `a = 1..15`) map 1-to-1 to exact `4x4` `Z[i]` matrices `(mats_re, mats_im)` with transpose sign `theta[a]` in `verification/verify_bound_magic_v1.py`.
  - Bell-diagonal Choi and partial-transpose inequalities `p_b >= 0`, `q_b >= 0` (`32` integer inequalities in `R^15`) map 1-to-1 to `A_ppt` / `b_ppt` in `verify_bound_magic_v1.py`, defining `PPT_2`.
  - Signed Clifford group `Cl(2)` (`11,520` elements generated over `Z[1/2, i]` from `{H_0, H_1, S_0, S_1, CNOT_{01}}`) generates all `60` pure stabilizer vertices `STAB_2` and leaves `PPT_2` invariant under unsigned permutations (`0 / 11,520` violations).
  - Exact `Q`-rational Motzkin-Burger Double Description BFS verifies that `PPT_2` has `4` unsigned orbits `[15, 45, 72, 120] = 252` vertices (`412` edges) and `STAB_2^\circ` has `8` signed orbits `[192, 240, 1920, 2304, 2304, 3840, 5760, 5760] = 22,320` facets (`2,154` edges).
  - Exact `Z[i]` 15-principal-minor verification `is_psd_4x4_zi` checks `D I_4 - sum (lambda_a y_a) P_a >= 0` across all `89,280` `(PPT_2 orbit rep, STAB_2 facet)` pairs (`neg = 0`, `tight = 44,352`), establishing `B_2 = STAB_2` and `Conjecture 4` at `n = 2`, while Holevo-Werner boundary checks confirm failures (`1,968` hits each) when either `PT` or `CP` is dropped.
  - Remaining questions (`Conjecture 4` for `n >= 3` and asymptotic `n = 1, 2` bound-magic existence across arbitrary stabilizer protocols) are isolated cleanly in `C3` (`OPEN`).

# Proof Certificate — Conditional order-nine result

## 1. Main theorem
For a family in the intersection of the compact preferred and stage signatures at order nine, a compact preferred realization with a stable extension implies compact stable realizability.

The published ZIP includes the Lean source, orbit checker, partition manifest and the companion-file digest list. Full LRAT replay requires the 1,611 compressed input files identified in the digest list. The six witness refutations are additional to the 1,605 direct and partition certificates.

## 2. Verification chain
1. **Lean 4.35.0 (`proof_files/CompactAFSec62N9Full.lean`, `Init` only, `0 sorryAx`, `-DwarningAsError=true`):**
   - `pLexLeader_exists`: Existence of $S_t \times S_{n-t}$ adjacent-row `lex_le` representative of $P$.
   - `one_blocker_not_stg`: Impossibility of `wa` ($E \in S$ extendable in $P$) under $S \in \Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(n)$.
   - `w1_notA_realizable_stb`: Constructive `killWitnessAtt` proof that $|W| = 1 \land \neg(A) \implies S \in \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(n)$.
   - `stg_empty_stb_of_nonstb` & `stg_dom_exists_of_cf`: Reduction to `BH` ($\mathrm{stb}(H) = \emptyset$, singleton domination, and two distinct $M_1 \neq M_2 \in W$ range-dominated by $S$ in $H$).
   - `cubeTree_exhaustive`: Completeness of pure-literal binary `CubeTree` partitions.
2. **Asymmetric `stb`-AF Witnesses (`witnesses/sec62_n9_asym_orbits.json.xz`):**
   - `5,553` explicit AFs (`t1`: `245`, `t5`: `24`, `t2`: `111`, `t4`: `407`, `t3`: `4,766`), each verified loopless with $\mathrm{stb}(G_{\mathrm{stb}}) = S$.
3. **Pure-RUP LRAT Refutations (`raw/*.lrat.xz` + `raw/manifest.json`):**
   - Direct UNSAT: `t8`, `t7_nowa`, `t6_nowa`.
   - Branch `(A)`: `A_t1`, `A_t5`, `A_t2`, `A_t4`, `A_t3`.
   - Branch `BH`: `BH_t1`, `BH_t5`, `BH_t2`, `BH_t4`, `BH_t3`.
   - `verification/verify_compact_af_sec62_n9_full.py` (`env -i python3 -I -B -O`) checks `POSCTRL` (`fam9T5/T4/T2` + `6` `wit_*.lrat.xz`), all `5,553` `G_stb` witnesses, all `CubeTree` completeness invariants, orbit-drop soundness, `NEGCTRL` (`4/4`), and replays all `1,605` static + CubeTree LRAT proofs (`19,190,611` RUP steps): `SEC62_N9_FULL_VERIFIED orbits=5553 lrat_proofs=1605 lrat_steps=19190611 negctrl=4/4`.

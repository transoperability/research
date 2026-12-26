# Mapping: arXiv:2611.28305v1 (WSCC 9-Bus Non-Kron DAE) <-> INTAKE Verification

STATUS: COMPLETE

- **Primary Source & Equations:** Kandivalasa & Netto, *Algebraic Observability for Power System Dynamic State Estimation*, `arXiv:2611.28305v1` (`2026-11-20`, §V & Table I) and authors' MATLAB symbolic scripts `case2a_wscc9_symbolic.m` (`264` lines) / `case2b_wscc9_symbolic.m` (`297` lines) from `github.com/akk2797/algebraicobservabilityforpsdse`.
- **Variables & Prolongation Correspondence:**
  - Machine indeterminates (`51` total, `17` per generator `i=1..3`): `[omega, Eqp, Edp, Efd, VR, RF, ddelta, domega, dEqp, dEdp, dEfd, dVR, dRF, Sdelta, Cdelta, dSdelta, dCdelta]`.
  - Unmeasured bus `b in {1..9} \ S` contributes `(V_b, Stheta_b, Ctheta_b)` + `q`-th time derivatives `(q=0..3)` constrained by unit circle `Stheta_b^2 + Ctheta_b^2 = 1` and its time derivatives; unmeasured generator bus `g in {1..3} \ S` additionally contributes `(I_g, Sphi_g, Cphi_g)` + `q`-th derivatives constrained by `Sphi_g^2 + Cphi_g^2 = 1` and its time derivatives.
  - `authors_stator_only`: differentiates ONLY the 6 generator stator equations (plus unmeasured generator unit-circle equations) up to $q=3$, leaving network $(P_b, Q_b)$ at $q=0$ (`verification/verify_wscc9_dae_v1.py`, `full_dae=False`).
  - `full_DAE_prolongation`: jointly differentiates the 6 stator equations, all 18 network $(P_b, Q_b)$ power-balance equations, and all unmeasured bus unit-circle constraints up to $q=3$ (`verification/verify_wscc9_dae_v1.py`, `full_dae=True`).
- **Lean 4 <-> Python Equivalence (`proof_files/Wscc9DaeStructural.lean`):**
  - `stator_only_case2b_deficit_lb` & `full_dae_case2b_surplus_at_q3` formalize the exact prolongation equation-vs-unknown counts `(62+32q, 75+24q)` and stator-only deficit lower bound `15 - 2*min(q,2) >= 11`.
  - `statorOnlyObs` (`64/512`) and `fullDaeCorridorObs` (`481/512` observable, `31` unobservable, `18` minimal size-2 pairs, `0` failures for $|S|\ge 4$) in `proof_files/Wscc9DaeStructural.lean` match 512-subset dual finite-field rank tests `1-to-1` (`m` bit $b-1 \in \{0..8\}$ corresponds to bus $b \in \{1..9\}$), separating formal counting/predicate identities in Lean from generic algebraic Jacobian rank verification in Python/SymPy.
- **Scoped Boundaries:** Finite-field generic ranks over `P1=2147483647` and `P2=2147483629` (plus pure SymPy `QQ` `DomainMatrix` `q=0,1` verification) establish *generic* algebraic observability under the polynomial lifting model assuming known constant `(TM, Vref)` inputs; specific numerical power-flow degeneracy points (where an equilibrium tangent vanishes) and `IEEE 39-bus` (`n_q=257`) are explicitly scoped out in `C3`.

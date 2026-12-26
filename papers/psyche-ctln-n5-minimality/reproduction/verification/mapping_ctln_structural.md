# Symbol & Theorem Mapping — `CtlnStructuralExclusion.lean` ↔ `ctln_n5_proof.md`

| Lean Symbol (`verification/CtlnStructuralExclusion.lean`) | Mathematical Object (`certificates/ctln_n5_proof.md`) |
|---|---|
| `nonadj_twin_eigenvector_u` | Row $u$ of $(K(e_u - e_v))_u = 1 - (1+\delta) = -\delta$ for non-adjacent twins. |
| `nonadj_twin_eigenvector_v` | Row $v$ of $(K(e_u - e_v))_v = (1+\delta) - 1 = +\delta = (-\delta)(-1)$. |
| `nonadj_twin_eigenvector_w` | Row $w \neq u, v$ of $(K(e_u - e_v))_w = K_{wu} - K_{wv} = 0$ (in-twins; dual left eigenvector for out-twins), proving $-K$ has exact eigenvalue $+\delta > 0$ ($\forall n \ge 2$). |
| `cycle3_module_positive_trace`, `cycle3_real_part_identity` | Directed `3`-cycle module $C=(a \to b \to c \to a)$ gives quadratic factor $\lambda^2 + e(1-e-q)\lambda + \dots$ of $\det(\lambda I + M_0)$ whose complex pair has positive real part $e(q+e-1)/2 > 0$ ($\forall n \ge 3, q > 1-\varepsilon$). |
| `row_domination_strict` | Strict row domination $K_{uj} \ge K_{vj}$ with $\exists j_0,\, K_{uj_0} > K_{vj_0}$ forbids any $x > 0$ with $Kx = 1$ ($\forall n \ge 2$). |

STATUS: COMPLETE

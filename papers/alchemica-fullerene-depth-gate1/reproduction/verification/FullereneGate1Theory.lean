/-
  FullereneGate1Theory.lean
  Pure Lean 4 (Init-only, zero Mathlib, zero external axioms, zero sorryAx)
  Universal arithmetic & cut-capacity theorems for IPR Fullerene k=3 Gate 1
  (Core_3(F - S1) cut-exclusion and interior zero-intact-face orientation locking).
-/

namespace FullereneGate1

/-- Exact topological disk curvature identity for any fullerene face patch
    with p_5 pentagons, p_6 hexagons, V_1 vertices, E_1 internal edges,
    d_2 boundary degree-2 vertices (outward cut edges L = d_2),
    and d_3 boundary internal-degree-3 vertices:
      d_2 = d_3 + 6 - p_5  (equivalently d_2 + p_5 = d_3 + 6). -/
theorem patch_curvature_identity (V1 E1 p5 p6 d2 d3 : Nat)
    (h_euler : V1 + p5 + p6 = E1 + 1)
    (h_deg : 2 * E1 + d2 = 3 * V1)
    (h_face : 5 * p5 + 6 * p6 + d2 + d3 = 2 * E1) :
    d2 + p5 = d3 + 6 := by
  omega

/-- Single-face cut specialization: p_5 <= 1 and d_3 = 0 gives L = 5 (pentagon) or 6 (hexagon). -/
theorem single_face_cut_size (p5 d2 : Nat)
    (h_curv : d2 + p5 = 6)
    (h_p5 : p5 ≤ 1) :
    d2 = 5 ∨ d2 = 6 := by
  omega

/-- Any separator U of size 4 (S1 of size 3 plus one Core_3 vertex u) has
    total degree capacity 12 < 14 = 7 + 7, impossible for two multi-face
    cyclic components under nontrivial cyclic edge-connectivity >= 7. -/
theorem one_cut_cyclic_impossible (c1 c2 eU : Nat)
    (hc1 : 7 ≤ c1)
    (hc2 : 7 ≤ c2)
    (hcap : c1 + c2 + 2 * eU ≤ 12) :
    False := by
  omega

/-- Any parallel edge in Core_3(F - S1) with complement >= 2 Core_3 vertices
    places 2 edges across each of the two multi-face boundaries plus k1, k2 from S1.
    Since |S1| = 3 bounds k1 + k2 <= 9, total cut sum <= 13 < 14, impossible!
    Hence any parallel edge in Core_3(F - S1) can ONLY come from a trivial
    single-face 3-neighbor suppression (or empty complement). -/
theorem parallel_edge_multiface_impossible (k1 k2 : Nat)
    (hc1 : 7 ≤ k1 + 2)
    (hc2 : 7 ≤ k2 + 2)
    (hS1 : k1 + k2 ≤ 9) :
    False := by
  omega

/-- Any nontrivial cyclic 2-cut {u, v} in Core_3(F - S1) yields a 5-vertex
    separator U = S1 ∪ {u, v} of total incidence 15. Both cyclic cuts >= 7 force
    U to be strictly independent (eU = 0), u,v not in E(F), and aK + bK >= 5.
    Moreover, since deg_Core3(u) = deg_Core3(v) = 3, aK + bK <= 6 and k1 + k2 >= 8. -/
theorem two_cut_rigid_margin (k1 k2 aK bK eU : Nat)
    (hc1 : 7 ≤ k1 + aK)
    (hc2 : 7 ≤ k2 + bK)
    (hcap : k1 + k2 + aK + bK + 2 * eU ≤ 15)
    (hS1 : k1 + k2 ≤ 9)
    (hdegK : aK + bK ≤ 6) :
    eU = 0 ∧ 5 ≤ aK + bK ∧ 8 ≤ k1 + k2 := by
  omega

/-- Leaf-side S1 budget around an interior zero-intact-face vertex x in Int(D):
    If a neighbor y1 of x peels (deg_D(y1) = 1), y1 uses at least 2 distinct
    vertices of S1 (by simple graph F), leaving at most 1 vertex of S1 outside
    the face of Core_3(D) containing y1. Hence at most ONE face of Core_3(D)
    can hold >= 2 vertices of S1, blocking leaf reflection across Core_3(D). -/
theorem leaf_side_budget (s_tot s_R1 s_R2 : Nat)
    (h_tot : s_R1 + s_R2 ≤ s_tot)
    (h_S1 : s_tot = 3)
    (h_leaf : 2 ≤ s_R1) :
    s_R2 ≤ 1 := by
  omega

#print axioms patch_curvature_identity
#print axioms single_face_cut_size
#print axioms one_cut_cyclic_impossible
#print axioms parallel_edge_multiface_impossible
#print axioms two_cut_rigid_margin
#print axioms leaf_side_budget

end FullereneGate1

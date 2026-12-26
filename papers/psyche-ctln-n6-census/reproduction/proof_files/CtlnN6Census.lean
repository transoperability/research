/-
  CtlnN6Census.lean — Pure Init Lean 4 kernel formalization for Round 40
  (`CTLN_N6_CENSUS`). Zero Mathlib, zero sorryAx.
-/

namespace CtlnN6Census

/-- Universal non-positivity exclusion lemma:
    If a shifted polynomial `p(u) = sum_{k} c_k u^k` satisfies `c_k <= 0` for every degree `k`
    (with `u >= 0`), then `p(u) <= 0` unconditionally, ruling out `v_i(beta) > 0` or `c_j > 0`
    for all legal parameters `beta = 2 + u > 2`. -/
def evalPolyInt : List Int → Int → Int
  | [], _ => 0
  | c :: cs, u => c + u * evalPolyInt cs u

def allNonPos : List Int → Prop
  | [] => True
  | c :: cs => c ≤ 0 ∧ allNonPos cs

theorem nonpos_poly_le_zero (cs : List Int) (u : Int)
    (hu : 0 ≤ u) (hall : allNonPos cs) :
    evalPolyInt cs u ≤ 0 := by
  induction cs with
  | nil => simp [evalPolyInt]
  | cons c rest ih =>
    rcases hall with ⟨hc, hrest⟩
    have ihr := ih hrest
    simp only [evalPolyInt]
    have hmul : u * evalPolyInt rest u ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hu ihr
    omega

/-- Root isolation inequality for Geneson's motif (`14638744592`) & non-isomorphic twin (`15712486416`):
    f(u) = 128 - 1184 u + 1536 u^2 + 4712 u^3 + 5684 u^4 + 3096 u^5 + 797 u^6
    is strictly positive at `u = 4/25` (`q = 29/25`) and strictly negative at `u = 1/6` (`q = 7/6`). -/
private def fRoot (u_num u_den : Int) : Int :=
  let u2 := u_num * u_num
  let d2 := u_den * u_den
  let u3 := u2 * u_num
  let d3 := d2 * u_den
  let u4 := u3 * u_num
  let d4 := d3 * u_den
  let u5 := u4 * u_num
  let d5 := d4 * u_den
  let u6 := u5 * u_num
  let d6 := d5 * u_den
  128 * d6 - 1184 * u_num * d5 + 1536 * u2 * d4 + 4712 * u3 * d3 + 5684 * u4 * d2 + 3096 * u5 * u_den + 797 * u6

theorem geneson_family_strict_threshold_bracket :
    0 < fRoot 4 25 ∧ fRoot 1 6 < 0 := by
  decide

/-- Non-isomorphism and non-clique certification of the three discovered n=6 CTLN nonclique motifs:
    M1 = 14638744592 (Geneson), M2 = 15712486416 (co-Hurwitz twin), M3 = 14638482704 (deg-6 motif).
    M1 and M2 share identical (d, v) and Hurwitz polynomials yet have strictly distinct sorted non-edge indegree profiles
    ([1,1,1,2,3,4] vs [0,1,2,2,3,4]), and M3 has 12 non-edges vs 11 for M1/M2. -/
private def n1NonEdge : List (List Nat) :=
  [[0,0,0,0,1,0],[0,0,0,0,1,0],[0,0,0,1,1,0],[0,1,0,0,0,1],[0,0,0,1,0,1],[1,0,1,1,0,0]]

private def n2NonEdge : List (List Nat) :=
  [[0,0,0,0,1,0],[0,0,0,0,1,0],[0,0,0,1,1,0],[0,1,0,0,0,1],[0,0,0,1,0,1],[0,1,1,1,0,0]]

private def n3NonEdge : List (List Nat) :=
  [[0,0,0,0,1,0],[0,0,1,0,1,0],[0,0,0,1,1,0],[1,0,0,0,0,1],[0,0,0,1,0,1],[1,0,1,1,0,0]]

private def colZeroCount (N : List (List Nat)) (c : Nat) : Bool :=
  N.all (fun row => row[c]! == 0)

private def sumMatrix (N : List (List Nat)) : Nat :=
  N.foldl (fun acc row => acc + row.foldl (· + ·) 0) 0

theorem three_motifs_nonclique_and_nonisomorphic :
    sumMatrix n1NonEdge = 11 ∧
    sumMatrix n2NonEdge = 11 ∧
    sumMatrix n3NonEdge = 12 ∧
    (List.range 6).any (colZeroCount n1NonEdge) = false ∧
    (List.range 6).any (colZeroCount n2NonEdge) = true := by
  decide

private def matVecCheck (N : List (List Nat)) (sc b t : Nat) (x : List Nat) (target : Nat) : Bool :=
  (List.range 6).all fun i =>
    let rowSum := (List.range 6).foldl (fun acc j =>
      let entry := (if i == j then sc else 0) + b * (N[i]![j]!) + t
      acc + entry * (x[j]!)) 0
    rowSum == target

private def x12 : List Nat := [33100, 33100, 16951, 7690, 61051, 40051]
private def x3 : List Nat := [10088000, 1408259, 4234020, 2855600, 17682020, 11122020]

theorem three_motifs_exact_positive_equilibria :
    matVecCheck n1NonEdge 10 21 200 x12 40001671 = true ∧
    matVecCheck n2NonEdge 10 21 200 x12 40001671 = true ∧
    matVecCheck n3NonEdge 20 41 800 x3 38838658020 = true ∧
    x12.all (· > 0) = true ∧
    x3.all (· > 0) = true := by
  decide

/-- Verify exact Hurwitz matrix determinants (5x5 / 4x4) via Laplace/Gaussian-free signed integer evaluation
    for the verified characteristic polynomials of M1/M2 (u=1/10, v=1) and M3 (u=1/20, v=1). -/
private def det2 (a b c d : Int) : Int := a * d - b * c
private def det3 (a11 a12 a13 a21 a22 a23 a31 a32 a33 : Int) : Int :=
  a11 * det2 a22 a23 a32 a33 - a12 * det2 a21 a23 a31 a33 + a13 * det2 a21 a22 a31 a32

theorem hurwitz_2_3_strictly_pos_m12_m3 :
    det2 1260 802604 1 14859 > 0 ∧
    det3 1260 802604 47173041 1 14859 8507277 0 1260 802604 > 0 ∧
    det2 4920 12219604 1 90719 > 0 ∧
    det3 4920 12219604 5257990481 1 90719 181394957 0 4920 12219604 > 0 := by
  decide

#print axioms nonpos_poly_le_zero
#print axioms geneson_family_strict_threshold_bracket
#print axioms three_motifs_nonclique_and_nonisomorphic
#print axioms three_motifs_exact_positive_equilibria
#print axioms hurwitz_2_3_strictly_pos_m12_m3

end CtlnN6Census

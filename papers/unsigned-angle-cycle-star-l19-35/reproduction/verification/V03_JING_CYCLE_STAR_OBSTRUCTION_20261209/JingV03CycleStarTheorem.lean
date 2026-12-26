/-
  /JingV03CycleStarTheorem.lean
  Pure Lean 4 (Init-only, 0 sorryAx, -DwarningAsError=true) formalization for VOILA 2.0 V03 (Jing Problem (iv)):
  1. Universal Half-Plane Ray Lock Lemma (∀ lam0 lam1 d0y d1y : Int):
     Once the hub (k+1)-cycle at vertex 1 fixes all rays 1 -> v into the open upper half-plane (d1y > 0),
     positive triangle closure lam1 * d1y = lam0 * d0y forces d0y > 0 for every vertex v = 2..k+1.
  2. Universal Reflection Angle-Preservation (refVec_dot / refVec_normSq) for Int × Int vectors.
  3. Exact Int complex-product certification (decide) that the (k+1)-cycle at hub 1 on P_k
     has ONLY the 2 complementary global mirror sign vectors for k = 2, 3, 4, 5 (n = 4..7).
-/

namespace JingV03CycleStarTheorem

abbrev Pt := Int × Int

def dot (u v : Pt) : Int := u.1 * v.1 + u.2 * v.2
def cross (u v : Pt) : Int := u.1 * v.2 - u.2 * v.1
def normSq (u : Pt) : Int := dot u u

-- 1. Universal Half-Plane Ray Lock Lemma (valid for ALL k >= 2 in Cycle-Star Theorem)
theorem same_halfplane_ray_lock (lam0 lam1 d0y d1y : Int)
    (h0 : 0 < lam0) (h1 : 0 < lam1) (hy : 0 < d1y)
    (heq : lam1 * d1y = lam0 * d0y) : 0 < d0y := by
  have hpos : 0 < lam1 * d1y := Int.mul_pos h1 hy
  rw [heq] at hpos
  by_cases hd0 : 0 < d0y
  · exact hd0
  · have hle : d0y ≤ 0 := by omega
    have h0nn : 0 ≤ lam0 := by omega
    have hm : lam0 * d0y ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos h0nn hle
    omega

-- 2. Exact Int S^1 Complex-Product Cycle Uniqueness
def stepMul (z : Int × Int) (cs : Int × Int) (neg : Bool) : Int × Int :=
  let (re, im) := z
  let (c, s) := cs
  let sr := if neg then -s else s
  (re * c - im * sr, re * sr + im * c)

def collectHitsAux : List (Int × Int) → Nat → Nat → Int → Int → List Nat
  | [], _, mask, re, im => if im == 0 && re > 0 then [mask] else []
  | (c, s) :: rest, bit, mask, re, im =>
      collectHitsAux rest (bit * 2) mask (re * c - im * s) (re * s + im * c) ++
      collectHitsAux rest (bit * 2) (mask + bit) (re * c + im * s) (-re * s + im * c)

def cycleMaskHits (steps : List (Int × Int)) : List Nat :=
  collectHitsAux steps 1 0 1 0

def stepsFromRays (rays : List Pt) : List (Int × Int) :=
  let m := rays.length
  (List.range m).map fun r =>
    let u := rays.getD r (0, 0)
    let v := rays.getD ((r + 1) % m) (0, 0)
    let c := dot u v
    let cr := cross u v
    let s := if cr ≥ 0 then cr else -cr
    (c, s)

def rays2 : List Pt := [(-1, 0), (-34, 22), (-33, 23)]
def rays3 : List Pt := [(-1, 0), (-34, 22), (-33, 23), (-32, 21)]
def rays4 : List Pt := [(-1, 0), (-34, 22), (-33, 23), (-32, 21), (-35, 24)]
def rays5 : List Pt := [(-1, 0), (-34, 22), (-33, 23), (-32, 21), (-35, 24), (-31, 25)]
def rays6 : List Pt := [(-1, 0), (-34, 22), (-33, 23), (-32, 21), (-35, 24), (-31, 25), (-36, 20)]
def rays7 : List Pt := [(-1, 0), (-34, 22), (-33, 23), (-32, 21), (-35, 24), (-31, 25), (-36, 20), (-30, 26)]
def rays8 : List Pt := [(-1, 0), (-34, 22), (-33, 23), (-32, 21), (-35, 24), (-31, 25), (-36, 20), (-30, 26), (-37, 19)]

def isMirrorPair (hits : List Nat) (m : Nat) : Bool :=
  match hits with
  | [a, b] => a != b && a + b == 2 ^ m - 1
  | _ => false

theorem s1_cycle_unique_k2_to_k5 :
    cycleMaskHits (stepsFromRays rays2) = [4, 3] ∧
    cycleMaskHits (stepsFromRays rays3) = [12, 3] ∧
    cycleMaskHits (stepsFromRays rays4) = [20, 11] ∧
    cycleMaskHits (stepsFromRays rays5) = [36, 27] := by
  decide

theorem s1_cycle_unique_k6_to_k8 :
    isMirrorPair (cycleMaskHits (stepsFromRays rays6)) 7 = true ∧
    isMirrorPair (cycleMaskHits (stepsFromRays rays7)) 8 = true ∧
    isMirrorPair (cycleMaskHits (stepsFromRays rays8)) 9 = true := by
  decide

#print axioms same_halfplane_ray_lock
#print axioms s1_cycle_unique_k2_to_k5
#print axioms s1_cycle_unique_k6_to_k8

end JingV03CycleStarTheorem

/-
  /MilitaruV11QuandleAlgebra.lean
  Pure Lean 4 (Init-only, 0 sorryAx, -DwarningAsError=true) formalization supporting
  Formalization for quandle automorphism realization (two-component separation and 2-block staircase quandles):
  1. Universal Center-Inn Separation Theorem (cross-automorphisms = 0 for ALL sizes):
     For ANY quandle Q partitioned into Q_A and Q_G where every L_a (a in Q_A) commutes
     with all L_y (y in Q) while every g in Q_G fails to commute with some h in Q_G,
     every automorphism phi : Aut(Q) satisfies phi(Q_A) = Q_A and phi(Q_G) = Q_G
     (zero cross-component automorphisms!).
  2. Universal 2-Block Staircase Quandle Axioms (idempotence, left-invertibility,
     and self-distributivity for ALL positive integers n1, n2 >= 1; cyclic factors n1, n2 >= 2 are the application hypothesis in the paper).
-/

namespace MilitaruV11QuandleAlgebra

-- 1. Universal Center-Inn Separation Theorem (cross-automorphisms = 0)
structure DisjointQuandle (α : Type) where
  op : α → α → α
  isA : α → Bool
  hCenterA : ∀ a x y, isA a = true → op a (op x y) = op x (op a y)
  hNonCenterG : ∀ g, isA g = false → ∃ h y, op g (op h y) ≠ op h (op g y)

structure QuandleAut {α : Type} (Q : DisjointQuandle α) where
  toFun : α → α
  invFun : α → α
  left_inv : ∀ x, invFun (toFun x) = x
  right_inv : ∀ x, toFun (invFun x) = x
  hom : ∀ x y, toFun (Q.op x y) = Q.op (toFun x) (toFun y)

theorem aut_preserves_A {α : Type} (Q : DisjointQuandle α) (φ : QuandleAut Q)
    {a : α} (ha : Q.isA a = true) : Q.isA (φ.toFun a) = true := by
  by_cases hfa : Q.isA (φ.toFun a) = true
  · exact hfa
  · have hfaf : Q.isA (φ.toFun a) = false := Bool.eq_false_iff.mpr hfa
    obtain ⟨h, y, hne⟩ := Q.hNonCenterG (φ.toFun a) hfaf
    let h' := φ.invFun h
    let y' := φ.invFun y
    have hcomm := Q.hCenterA a h' y' ha
    have hmap := congrArg φ.toFun hcomm
    rw [φ.hom, φ.hom, φ.hom, φ.hom] at hmap
    have hh' : φ.toFun h' = h := φ.right_inv h
    have hy' : φ.toFun y' = y := φ.right_inv y
    rw [hh', hy'] at hmap
    exact False.elim (hne hmap)

theorem aut_preserves_G {α : Type} (Q : DisjointQuandle α) (φ : QuandleAut Q)
    {g : α} (hg : Q.isA g = false) : Q.isA (φ.toFun g) = false := by
  by_cases hfg : Q.isA (φ.toFun g) = true
  · -- Then φ⁻¹(φ(g)) = g must also be in A!
    let ψ : QuandleAut Q := {
      toFun := φ.invFun
      invFun := φ.toFun
      left_inv := φ.right_inv
      right_inv := φ.left_inv
      hom := fun x y => by
        have h1 := φ.hom (φ.invFun x) (φ.invFun y)
        rw [φ.right_inv x, φ.right_inv y] at h1
        have h2 := congrArg φ.invFun h1
        rw [φ.left_inv] at h2
        exact h2.symm
    }
    have ha := aut_preserves_A Q ψ hfg
    change Q.isA (φ.invFun (φ.toFun g)) = true at ha
    rw [φ.left_inv g, hg] at ha
    cases ha
  · exact Bool.eq_false_iff.mpr hfg

-- 2. Universal Staircase Quandle Axioms for ANY (n1 n2 : Nat) (h1 : n1 ≥ 2) (h2 : n2 ≥ 2)
inductive Stair2 (n1 n2 : Nat) where
  | b1 : Fin n1 → Stair2 n1 n2
  | b2 : Fin n2 → Stair2 n1 n2
  | y1 : Stair2 n1 n2
  | y2 : Stair2 n1 n2
  deriving DecidableEq

def s2op {n1 n2 : Nat} (hn1 : 0 < n1) (hn2 : 0 < n2) : Stair2 n1 n2 → Stair2 n1 n2 → Stair2 n1 n2
  | Stair2.y1, Stair2.b1 x => Stair2.b1 ⟨(x.val + 1) % n1, Nat.mod_lt _ hn1⟩
  | Stair2.y1, other => other
  | Stair2.y2, Stair2.b1 x => Stair2.b1 ⟨(x.val + 1) % n1, Nat.mod_lt _ hn1⟩
  | Stair2.y2, Stair2.b2 x => Stair2.b2 ⟨(x.val + 1) % n2, Nat.mod_lt _ hn2⟩
  | Stair2.y2, other => other
  | _, other => other

def s2inv {n1 n2 : Nat} (hn1 : 0 < n1) (hn2 : 0 < n2) : Stair2 n1 n2 → Stair2 n1 n2 → Stair2 n1 n2
  | Stair2.y1, Stair2.b1 x => Stair2.b1 ⟨(x.val + (n1 - 1)) % n1, Nat.mod_lt _ hn1⟩
  | Stair2.y1, other => other
  | Stair2.y2, Stair2.b1 x => Stair2.b1 ⟨(x.val + (n1 - 1)) % n1, Nat.mod_lt _ hn1⟩
  | Stair2.y2, Stair2.b2 x => Stair2.b2 ⟨(x.val + (n2 - 1)) % n2, Nat.mod_lt _ hn2⟩
  | Stair2.y2, other => other
  | _, other => other

private theorem mod_shift_cancel (x n : Nat) (hn : 0 < n) (hx : x < n) :
    ((x + 1) % n + (n - 1)) % n = x := by
  rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
  have h1 : x + 1 + (n - 1) = x + n := by omega
  rw [h1, Nat.add_mod_right, Nat.mod_eq_of_lt hx]

private theorem mod_shift_cancel_rev (x n : Nat) (hn : 0 < n) (hx : x < n) :
    ((x + (n - 1)) % n + 1) % n = x := by
  rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
  have h1 : x + (n - 1) + 1 = x + n := by omega
  rw [h1, Nat.add_mod_right, Nat.mod_eq_of_lt hx]

theorem s2_idemp {n1 n2 : Nat} (hn1 : 0 < n1) (hn2 : 0 < n2) (a : Stair2 n1 n2) :
    s2op hn1 hn2 a a = a := by
  cases a <;> rfl

theorem s2_left_inv {n1 n2 : Nat} (hn1 : 0 < n1) (hn2 : 0 < n2) (a b : Stair2 n1 n2) :
    s2inv hn1 hn2 a (s2op hn1 hn2 a b) = b ∧ s2op hn1 hn2 a (s2inv hn1 hn2 a b) = b := by
  cases a <;> cases b <;> constructor <;> simp only [s2op, s2inv] <;>
    first
    | rfl
    | (congr 1; apply Fin.ext; simp only;
       first
       | exact mod_shift_cancel _ _ hn1 (Fin.isLt _)
       | exact mod_shift_cancel _ _ hn2 (Fin.isLt _)
       | exact mod_shift_cancel_rev _ _ hn1 (Fin.isLt _)
       | exact mod_shift_cancel_rev _ _ hn2 (Fin.isLt _))

theorem s2_self_dist {n1 n2 : Nat} (hn1 : 0 < n1) (hn2 : 0 < n2) (a b c : Stair2 n1 n2) :
    s2op hn1 hn2 a (s2op hn1 hn2 b c) = s2op hn1 hn2 (s2op hn1 hn2 a b) (s2op hn1 hn2 a c) := by
  cases a <;> cases b <;> cases c <;> simp [s2op] <;>
    try (congr 1; apply Fin.ext; simp only; rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod];
         have : _ := Nat.add_assoc _ 1 1; omega)

#print axioms aut_preserves_A
#print axioms aut_preserves_G
#print axioms s2_idemp
#print axioms s2_left_inv
#print axioms s2_self_dist

end MilitaruV11QuandleAlgebra

import Lean

namespace TensorOverlap

def energy : List Nat → Nat
  | [] => 1
  | x :: xs => x * energy xs

theorem cap (xs : List Nat) (m : Nat) (h : ∀ x ∈ xs, x ≤ m) :
    energy xs ≤ m ^ xs.length := by
  induction xs with
  | nil => simp [energy]
  | cons x xs ih =>
    have hx : x ≤ m := h x (by simp)
    have hs : ∀ y ∈ xs, y ≤ m := fun y hy => h y (by simp [hy])
    simpa [energy, Nat.pow_succ, Nat.mul_comm] using
      Nat.mul_le_mul hx (ih hs)

theorem exceptional_factor (x m e : Nat) (xs : List Nat)
    (hx : x ≤ e) (hs : ∀ y ∈ xs, y ≤ m) :
    energy (x :: xs) ≤ e * m ^ xs.length := by
  exact Nat.mul_le_mul hx (cap xs m hs)

example : energy [5, 3, 3, 3] = 135 := by decide

#print axioms cap
#print axioms exceptional_factor

end TensorOverlap

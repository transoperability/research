/-
Bridge: the 114 witness theorems of `FourFactorWitnesses.lean` (`resolvesB … = true`, checked by `decide`)
imply that each printed question list resolves the board, via `FourFactorFormal.resolvesB_sound`.
-/
import FourFactorWitnesses
import FourFactorFormal

theorem nodupB_agree : ∀ l : List Nat, nodupB l = FourFactorFormal.nodupB l
  | [] => rfl
  | x :: xs => by simp [nodupB, FourFactorFormal.nodupB, nodupB_agree xs]

theorem resolvesB_agree (n0 n1 n2 n3 : Nat) (Q : List (Nat × Nat × Nat × Nat)) :
    resolvesB n0 n1 n2 n3 Q = FourFactorFormal.resolvesB n0 n1 n2 n3 Q := by
  have hp : ∀ s, packK Q s = FourFactorFormal.packK Q s := by
    intro s; rw [FourFactorFormal.packK_eq_foldl]; rfl
  unfold resolvesB FourFactorFormal.resolvesB
  rw [nodupB_agree]
  have hs : secretsK n0 n1 n2 n3 = FourFactorFormal.secretsK n0 n1 n2 n3 := rfl
  rw [hs, show (packK Q) = (FourFactorFormal.packK Q) from funext hp]

/-- Every witness theorem `resolvesB n0 n1 n2 n3 Q = true` gives legal questions and an injective answer map. -/
theorem witness_resolves (n0 n1 n2 n3 : Nat) (Q : List (Nat × Nat × Nat × Nat))
    (h : resolvesB n0 n1 n2 n3 Q = true) :
    (∀ q ∈ Q, FourFactorFormal.inBox n0 n1 n2 n3 q) ∧
    (∀ s t, FourFactorFormal.inBox n0 n1 n2 n3 s → FourFactorFormal.inBox n0 n1 n2 n3 t →
      (∀ q ∈ Q, FourFactorFormal.scoreK q s = FourFactorFormal.scoreK q t) → s = t) :=
  FourFactorFormal.resolvesB_sound n0 n1 n2 n3 Q ((resolvesB_agree n0 n1 n2 n3 Q) ▸ h)

/-- Example on one late cell. -/
example := witness_resolves 4 4 5 6 _ w4_4_5_6_m8

#print axioms resolvesB_agree
#print axioms witness_resolves

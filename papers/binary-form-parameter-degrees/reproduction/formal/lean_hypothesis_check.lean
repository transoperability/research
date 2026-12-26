/-
  Non-vacuity check for the hypotheses of T01-T10 in src/han_binary_form_hsop.lean.
  Each block exhibits concrete values satisfying all hypotheses of one theorem,
  and evaluates the bound functions (copied verbatim) so the conclusions are
  seen to be non-trivial numeric statements. Core Lean only.
-/
namespace HsopHypCheck

def tauBound (n r : Nat) : Nat :=
  (2 * n - r) * (r - 1) + 6 * (r - 2) * (r * (r - 1) - 1) + 2 * (r - 1) * (r - 3) + 4 * (r - 3) * (r - 4)
def d1Bound (n r : Nat) : Nat :=
  (n - 1) + (3 * (r - 2) - 2) * (r * (r - 1) - 1) + (r - 2) * (r - 3) + (r - 3) * (r - 4)

-- T01: no hypotheses beyond m : Nat.  T04, T10: closed statements.
-- T02 (k >= 1):
example : ∃ k : Nat, 1 ≤ k := ⟨1, by decide⟩
-- T03 (j <= 3a, 2j <= 3b), with a + b = j exactly (tight, not vacuous):
example : ∃ j a b : Nat, j ≤ 3 * a ∧ 2 * j ≤ 3 * b ∧ a + b = j := ⟨3, 1, 2, by decide⟩
-- T05 (3 <= r <= n, and the n >= 5 branch):
example : ∃ n r : Nat, 3 ≤ r ∧ r ≤ n ∧ 5 ≤ n := ⟨5, 5, by decide⟩
-- T06 (3 <= r <= n, 1 <= a, 2a < n, r <= n - a + 1, and n >= 5); the n = 5 case
-- with r = 4, a = 2 is the binding one (n - 2a = 1):
example : ∃ n r a : Nat, 3 ≤ r ∧ r ≤ n ∧ 1 ≤ a ∧ 2 * a < n ∧ r ≤ n - a + 1 ∧ 5 ≤ n :=
  ⟨5, 4, 2, by decide⟩
example : tauBound 5 4 = 156 ∧ (5 - 2 * 2) * (3 * 5 * 4 * 3) = 180 := by decide
example : d1Bound 80 80 = 1477945 ∧ 3 * 80 * 79 * 78 = 1478880 := by decide
-- T07 (p >= 4), T08 (t >= 3), T09 (t >= 1):
example : ∃ p : Nat, 4 ≤ p := ⟨4, by decide⟩
example : ∃ t : Nat, 3 ≤ t := ⟨3, by decide⟩
example : ∃ h t : Nat, 1 ≤ h ∧ 1 ≤ t := ⟨5, 2, by decide⟩

end HsopHypCheck

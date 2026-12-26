namespace KeySupportArithmetic

theorem cooccurrence_factor (n : Nat) (hn : 5 ≤ n) :
    2 * (n * (n + 1)) ≤ 3 * (n * (n - 1)) := by
  have h : 2 * (n + 1) ≤ 3 * (n - 1) := by omega
  have scaled := Nat.mul_le_mul_left n h
  calc
    2 * (n * (n + 1)) = n * (2 * (n + 1)) := by ac_rfl
    _ ≤ n * (3 * (n - 1)) := scaled
    _ = 3 * (n * (n - 1)) := by ac_rfl

theorem six_input_singleton_bounds (k : Nat) :
    (k < 42 → 18 < 60 - k) ∧ (k < 43 → 17 < 60 - k) := by omega

theorem entropy_log_comparison : (13 : Nat)^2 * 63^5 > 12^2 * 65^5 := by decide

end KeySupportArithmetic

#print axioms KeySupportArithmetic.cooccurrence_factor
#print axioms KeySupportArithmetic.entropy_log_comparison
#eval IO.println "KEY_SUPPORT_LEAN_PASS"

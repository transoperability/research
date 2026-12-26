# Lean 4 statement and dependency transcript

The five natural-number declarations verify arithmetic used in the text. The group-theoretic arguments are given in the manuscript. The output below is from Lean 4.35.0 with the five fully applied names queried using #check and their dependencies using #print axioms.

```text
'RackSimpleCenterless.psl2_even_no_galois_resonance' depends on axioms: [propext, Classical.choice, Quot.sound]
'RackSimpleCenterless.psl2_odd_no_galois_resonance' depends on axioms: [propext, Classical.choice, Quot.sound]
'RackSimpleCenterless.suzuki_no_galois_resonance' depends on axioms: [propext, Classical.choice, Quot.sound]
'RackSimpleCenterless.psl3_prime_singer_no_tau' depends on axioms: [propext, Quot.sound]
'RackSimpleCenterless.frobenius_unit_fixes_subgroup' depends on axioms: [propext]
RackSimpleCenterless.psl2_even_no_galois_resonance : ∀ (f k : Nat),
  3 ≤ f →
    1 ≤ k →
      k < f →
        have m := 2 ^ f - 1;
        2 ^ k % m ≠ 1 ∧ 2 ^ k % m ≠ m - 1
RackSimpleCenterless.psl2_odd_no_galois_resonance : ∀ (p f k : Nat),
  3 ≤ p →
    2 ≤ f →
      11 ≤ p ^ f →
        1 ≤ k →
          k < f →
            have m := (p ^ f - 1) / 2;
            p ^ k % m ≠ 1 ∧ p ^ k % m ≠ m - 1
RackSimpleCenterless.suzuki_no_galois_resonance : ∀ (m k : Nat),
  1 ≤ m →
    1 ≤ k →
      k < 2 * m + 1 →
        have mod := 2 ^ (2 * m + 1) - 1;
        2 ^ k % mod ≠ 1 ∧ 2 ^ k % mod ≠ mod - 1
RackSimpleCenterless.psl3_prime_singer_no_tau : ∀ (p : Nat),
  2 ≤ p →
    have M := p * p + p + 1;
    M - 1 ≠ 1 ∧
      M - 1 ≠ p ∧
        M - 1 ≠ p * p ∧
          (3 ∣ M →
            have K := M / 3;
            K - 1 ≠ 1 ∧ K - 1 ≠ p ∧ K - 1 ≠ p * p ∧ 2 * K - 1 ≠ 1 ∧ 2 * K - 1 ≠ p ∧ 2 * K - 1 ≠ p * p)
@RackSimpleCenterless.frobenius_unit_fixes_subgroup : ∀ {p : Nat} (H : Nat → Prop),
  H 1 → ∀ (u : Nat), (∀ (h : Nat), H h → H (u * h % p)) → u < p → H u
```

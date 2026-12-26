namespace CyclicOrderArithmetic

theorem group_size_identity :
    3 * 5 * 17 * 257 * 641 * 65537 * 274177 * 6700417 * 67280421310721 = 2 ^ 128 - 1 := by
  decide

/-- Fermat factorizations underlying the 9 primes:
    F_5 = 2^32 + 1 = 641 * 6700417, F_6 = 2^64 + 1 = 274177 * 67280421310721. -/
theorem fermat_f5_f6_factors :
    641 * 6700417 = 2 ^ 32 + 1 ∧
    274177 * 67280421310721 = 2 ^ 64 + 1 := by
  decide

theorem overlap_example : 15 + 51 + 85 + 1 = 127 + 3 + 5 + 17 := by decide

#print axioms group_size_identity
#print axioms fermat_f5_f6_factors
#print axioms overlap_example

end CyclicOrderArithmetic

# Mapping: Lean `KurzV01N77AllK.v01_a_n77_impossible_all_k` ↔ claim C1

Formal statement: every value `P : Pless77` leads to `False`. A `Pless77` is a dimension `k : Nat`, natural numbers A9, A18, …, A72 (weights 9i ≤ 77), B3, B4, the hypothesis `2 ∣ A9`, and the five Pless power moments t = 0..4 for length 77 over F_3, multiplied by 81 = 3^4 so that every k is allowed:
Σ_w C(77−w, t) A_w = 3^{k−t} Σ_{j≤t} C(77−j, t−j) B_j with A_0 = B_0 = 1 and B_1 = B_2 = 0.

From a code to a `Pless77`: let C be a projective 9-divisible [77, k]_3 code.
1. 9-divisibility: A_w = 0 unless 9 | w, so the weights are 9, 18, …, 72 (81 > 77).
2. Projectivity: the dual code has minimum distance ≥ 3, so B_1 = B_2 = 0; B_3, B_4 are counts of dual codewords, hence natural numbers.
3. The Pless power moments (equivalent to the MacWilliams identities, a standard theorem) give hp0–hp4; the binomial constants were checked: C(77,2) = 2926, C(77,3) = 73150, C(77,4) = 1353275, C(74,1) = 74, and the A-coefficients C(77−9i, t).
4. Evenness: c ↦ 2c is a fixed-point-free involution on nonzero codewords of F_3^77 that preserves weight, so 2 | A_9 (`hEvenA9`).
So every such code gives a `Pless77`, and the theorem shows none exists, for every k.

Checked on 2026-12-09: Lean 4.35.0 `-DwarningAsError=true` exit 0, no `sorry` in the file, `#print axioms` lists only propext and Quot.sound.

STATUS: COMPLETE

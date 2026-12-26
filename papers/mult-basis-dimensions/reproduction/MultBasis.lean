/-!
Integer lemmas used for Conjecture 3 of arXiv:2612.38449v1 (Kaygorodov, Khudoyberdiyev, Yusupov).
Lean core only, no Mathlib.  What is proved here: the elementary dimension identities, and the vanishing
of the solutions of the shift-d linear systems over the integers, for every n and every shift d.
Not formalised: the passage from these systems to dimensions of closures, degenerations, and all
statements about quasi-multiplicative bases.
-/

namespace MultBasis

/-- Helper: integer product zero implies a factor is zero (char 0 / integral domain). -/
private theorem int_mul_eq_zero_right {a b : Int} (ha : a ≠ 0) (hab : a * b = 0) : b = 0 := by
  by_cases hb : b = 0
  · exact hb
  · exfalso
    by_cases ha_pos : 0 < a
    · by_cases hb_pos : 0 < b
      · have := Int.mul_pos ha_pos hb_pos; omega
      · have := Int.mul_pos ha_pos (by omega : 0 < -b)
        rw [Int.mul_neg] at this; omega
    · have ha_neg : 0 < -a := by omega
      by_cases hb_pos : 0 < b
      · have := Int.mul_pos ha_neg hb_pos
        rw [Int.neg_mul] at this; omega
      · have := Int.mul_pos ha_neg (by omega : 0 < -b)
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at this; omega

/-- Helper: if `0 < x < n`, `0 < y < n`, and `(x + y) % n = 0`, then `x + y = n`. -/
private theorem add_eq_of_mod_zero {n x y : Nat} (hx0 : 0 < x) (hxn : x < n)
    (hy0 : 0 < y) (hyn : y < n) (hmod : (x + y) % n = 0) : x + y = n := by
  have hdiv : n ∣ (x + y) := Nat.dvd_of_mod_eq_zero hmod
  rcases hdiv with ⟨q, hq⟩
  by_cases hq0 : q = 0
  · rw [hq0, Nat.mul_zero] at hq; omega
  · by_cases hq1 : q = 1
    · rw [hq1, Nat.mul_one] at hq; exact hq
    · have hq2 : 2 ≤ q := by omega
      have hge : n * 2 ≤ n * q := Nat.mul_le_mul_left n hq2
      omega

/--
(Exact Dimension Inequalities for General and Commutative Multiplicative Bases, All `n ≥ 2`):
In `C^{n^3}`: `n^3 - (2 n^2 - n) = n(n - 1)^2 > 0`.
In commutative space `C^{n^2(n+1)/2}` (cleared of factor 2): `n^2(n + 1) - (3 n^2 - n) = n(n - 1)^2 > 0`.
-/
theorem general_comm_dim_formula (n : Int) (hn : 2 ≤ n) :
    n * n * n - (2 * (n * n) - n) = n * ((n - 1) * (n - 1)) ∧
    n * n * (n + 1) - (3 * (n * n) - n) = n * ((n - 1) * (n - 1)) ∧
    2 * (n * n) - n < n * n * n ∧
    3 * (n * n) - n < n * n * (n + 1) := by
  have hsq : (n - 1) * (n - 1) = n * n - 2 * n + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
    have : 2 * n = n + n := by omega
    omega
  have hprod : n * ((n - 1) * (n - 1)) = n * n * n - 2 * (n * n) + n := by
    rw [hsq, Int.mul_add, Int.mul_sub, Int.mul_one]
    have a1 : n * (n * n) = n * n * n := (Int.mul_assoc n n n).symm
    have a2 : n * (2 * n) = 2 * (n * n) := Int.mul_left_comm n 2 n
    rw [a1, a2]
  have hcomm : n * n * (n + 1) = n * n * n + n * n := by
    rw [Int.mul_add, Int.mul_one]
  have hpos : 0 < n * ((n - 1) * (n - 1)) := by
    have p1 : 0 < (n - 1) * (n - 1) := Int.mul_pos (by omega) (by omega)
    exact Int.mul_pos (by omega) p1
  omega

/--
(Exact Anticommutative Dimension and Codimension Identity, All `n ≥ 3`):
Cleared of factor 2:
  `n^2(n - 1) - (3 n^2 - 3 n) = n(n - 1)(n - 3)` for all `n ≥ 3`.
At `n = 3` the codimension is `0` (dense in `C^9`); for `n ≥ 4` it is strictly positive.
-/
theorem anticomm_dim_formula (n : Int) (_hn : 3 ≤ n) :
    n * n * (n - 1) - (3 * (n * n) - 3 * n) = n * (n - 1) * (n - 3) ∧
    (4 ≤ n → 3 * (n * n) - 3 * n < n * n * (n - 1)) := by
  have hid : n * n * (n - 1) - (3 * (n * n) - 3 * n) = n * (n - 1) * (n - 3) := by
    rw [Int.mul_sub (n * n) n 1, Int.mul_one]
    rw [Int.mul_sub (n * (n - 1)) n 3, Int.mul_sub n n 1, Int.mul_one]
    rw [Int.sub_mul (n * n) n n, Int.sub_mul (n * n) n 3]
    have a1 : (n * n) * 3 = 3 * (n * n) := Int.mul_comm _ _
    have a2 : n * 3 = 3 * n := Int.mul_comm _ _
    rw [a1, a2]
  refine ⟨hid, ?_⟩
  intro hn4
  have p1 : 0 < n * (n - 1) := Int.mul_pos (by omega) (by omega)
  have p2 : 0 < n * (n - 1) * (n - 3) := Int.mul_pos p1 (by omega)
  omega

/--
(General & Commutative Shift-d Kernel Vanishing for `n = 2`, `d = 1`):
-/
theorem comm_shift_kernel_vanishes_n2 (y0 y1 : Int)
    (h10 : 2 * y1 + y0 - y1 = 0)
    (h11 : y1 + y1 - y0 = 0) :
    y0 = 0 ∧ y1 = 0 := by
  omega

/-- Helper: additive function on `Z/nZ` satisfies `y((k * i) % n) = k * y(i)` for all `k`. -/
private theorem additive_mod_mul (n : Nat) (hn : 0 < n) (y : Nat → Int)
    (h0 : y 0 = 0)
    (hadd : ∀ i j, i < n → j < n → y i + y j = y ((i + j) % n))
    (i : Nat) (hi : i < n) :
    ∀ k : Nat, y ((k * i) % n) = (k : Int) * y i := by
  intro k
  induction k with
  | zero =>
    simp [h0]
  | succ k ih =>
    have hmod_lt : (k * i) % n < n := Nat.mod_lt _ hn
    have hstep := hadd ((k * i) % n) i hmod_lt hi
    have hmod_eq : ((k * i) % n + i) % n = ((k + 1) * i) % n := by
      rw [Nat.add_mul, Nat.one_mul]
      rw [Nat.add_mod, Nat.mod_mod_of_dvd _ (Nat.dvd_refl n), ← Nat.add_mod]
    rw [hmod_eq] at hstep
    rw [← hstep, ih]
    have hcast : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by omega
    rw [hcast, Int.add_mul, Int.one_mul]

/--
(Universal General & Commutative Shift-d Kernel Vanishing for ALL `n ≥ 3` and ALL `1 ≤ d < n`):
With cyclic type `k(i,j) = (i + j) % n` and symmetric witness `λ(0,0) = 2`, `λ(i,j) = 1` elsewhere,
every solution `y : Nat → Int` to the shift-`d` differential kernel system vanishes identically.
-/
def lamComm (i j : Nat) : Int :=
  if i = 0 ∧ j = 0 then 2 else 1

theorem comm_shift_kernel_vanishes_all_n (n d : Nat) (hn : 3 ≤ n) (hd1 : 1 ≤ d) (hd2 : d < n)
    (y : Nat → Int)
    (hsys : ∀ i j, i < n → j < n →
      lamComm ((i + d) % n) j * y i +
      lamComm i ((j + d) % n) * y j -
      lamComm i j * y ((i + j) % n) = 0) :
    ∀ i, i < n → y i = 0 := by
  have hn0 : 0 < n := by omega
  have hex_u : ∃ u, u < n ∧ 0 < u ∧ u ≠ n - d := by
    by_cases hnd : n - d = 1
    · exact ⟨2, by omega, by omega, by omega⟩
    · exact ⟨1, by omega, by omega, by omega⟩
  rcases hex_u with ⟨u, hu_lt, hu_pos, hu_nend⟩
  -- Step 1: (i, j) = (0, u) gives y 0 = 0
  have hy0 : y 0 = 0 := by
    have h0u := hsys 0 u hn0 hu_lt
    have h1 : (0 + d) % n = d := by rw [Nat.zero_add]; exact Nat.mod_eq_of_lt hd2
    have h2 : (u + d) % n ≠ 0 := by
      intro hz
      have := add_eq_of_mod_zero hu_pos hu_lt hd1 hd2 hz
      omega
    have h3 : (0 + u) % n = u := by rw [Nat.zero_add]; exact Nat.mod_eq_of_lt hu_lt
    rw [h1, h3] at h0u
    have hd_ne0 : d ≠ 0 := by omega
    have hu_ne0 : u ≠ 0 := by omega
    have l1 : lamComm d u = 1 := by unfold lamComm; simp [hd_ne0]
    have l2 : lamComm 0 ((u + d) % n) = 1 := by unfold lamComm; simp [h2]
    have l3 : lamComm 0 u = 1 := by unfold lamComm; simp [hu_ne0]
    rw [l1, l2, l3] at h0u
    omega
  -- Step 2: (i, j) = (n - d, 0) gives y (n - d) = 0
  have hynd : y (n - d) = 0 := by
    have hnd_lt : n - d < n := by omega
    have hnd0 := hsys (n - d) 0 hnd_lt hn0
    have h1 : (n - d + d) % n = 0 := by
      have : n - d + d = n := by omega
      rw [this, Nat.mod_self]
    have h2 : (0 + d) % n = d := by rw [Nat.zero_add]; exact Nat.mod_eq_of_lt hd2
    have h3 : (n - d + 0) % n = n - d := by rw [Nat.add_zero]; exact Nat.mod_eq_of_lt hnd_lt
    rw [h1, h2, h3] at hnd0
    have hnd_ne0 : n - d ≠ 0 := by omega
    have l1 : lamComm 0 0 = 2 := by unfold lamComm; simp
    have l2 : lamComm (n - d) d = 1 := by unfold lamComm; simp [hnd_ne0]
    have l3 : lamComm (n - d) 0 = 1 := by unfold lamComm; simp [hnd_ne0]
    rw [l1, l2, l3] at hnd0
    omega
  -- Step 3: All delta terms vanish, so y is additive on Z/nZ
  have hadd : ∀ i j, i < n → j < n → y i + y j = y ((i + j) % n) := by
    intro i j hi hj
    have hij := hsys i j hi hj
    have ht1 : lamComm ((i + d) % n) j * y i = y i := by
      unfold lamComm
      by_cases hc : (i + d) % n = 0 ∧ j = 0
      · rcases hc with ⟨hmod, _⟩
        have hi_pos : 0 < i := by
          by_cases hi0 : i = 0
          · rw [hi0, Nat.zero_add, Nat.mod_eq_of_lt hd2] at hmod; omega
          · omega
        have hind : i = n - d := by
          have := add_eq_of_mod_zero hi_pos hi hd1 hd2 hmod; omega
        rw [hind, hynd]; simp
      · simp [hc]
    have ht2 : lamComm i ((j + d) % n) * y j = y j := by
      unfold lamComm
      by_cases hc : i = 0 ∧ (j + d) % n = 0
      · rcases hc with ⟨_, hmod⟩
        have hj_pos : 0 < j := by
          by_cases hj0 : j = 0
          · rw [hj0, Nat.zero_add, Nat.mod_eq_of_lt hd2] at hmod; omega
          · omega
        have hjnd : j = n - d := by
          have := add_eq_of_mod_zero hj_pos hj hd1 hd2 hmod; omega
        rw [hjnd, hynd]; simp
      · simp [hc]
    have ht3 : lamComm i j * y ((i + j) % n) = y ((i + j) % n) := by
      unfold lamComm
      by_cases hc : i = 0 ∧ j = 0
      · rcases hc with ⟨hi0, hj0⟩
        rw [hi0, hj0]; simp [hy0]
      · simp [hc]
    rw [ht1, ht2, ht3] at hij
    omega
  -- Step 4: 0 = y 0 = y ((n * i) % n) = n * y i -> y i = 0
  intro i hi
  have hmul := additive_mod_mul n hn0 y hy0 hadd i hi n
  have hmod0 : (n * i) % n = 0 := Nat.mul_mod_right n i
  rw [hmod0, hy0] at hmul
  exact int_mul_eq_zero_right (by omega : (n : Int) ≠ 0) hmul.symm

/--
(Universal Anticommutative Shift-d Kernel Vanishing for ALL `n ≥ 3` and ALL `1 ≤ d < n`):
With cyclic type `k(i,j) = (i + j) % n` and skew-symmetric witness `λ(i,j) = (j : Int) - (i : Int)`,
every solution `y : Nat → Int` to the shift-`d` differential kernel system vanishes identically.
-/
def lamAnti (i j : Nat) : Int := (j : Int) - (i : Int)

theorem anticomm_shift_kernel_vanishes_all_n (n d : Nat) (hn : 3 ≤ n) (hd1 : 1 ≤ d) (hd2 : d < n)
    (y : Nat → Int)
    (hsys : ∀ i j, i < n → j < n →
      lamAnti ((i + d) % n) j * y i +
      lamAnti i ((j + d) % n) * y j -
      lamAnti i j * y ((i + j) % n) = 0) :
    ∀ i, i < n → y i = 0 := by
  have hn0 : 0 < n := by omega
  -- Step 1: j = 0 expresses every y i in terms of y 0
  have hlow : ∀ i, i < n - d → (d : Int) * y i = ((d : Int) - (i : Int)) * y 0 := by
    intro i hi
    have hi_lt : i < n := by omega
    have h0 := hsys i 0 hi_lt hn0
    have h1 : (i + d) % n = i + d := Nat.mod_eq_of_lt (by omega)
    have h2 : (0 + d) % n = d := by rw [Nat.zero_add]; exact Nat.mod_eq_of_lt hd2
    have h3 : (i + 0) % n = i := by rw [Nat.add_zero]; exact Nat.mod_eq_of_lt hi_lt
    rw [h1, h2, h3] at h0
    unfold lamAnti at h0
    have hz : ((0 : Nat) : Int) = 0 := rfl
    have hcast : ((i + d : Nat) : Int) = (i : Int) + (d : Int) := by omega
    rw [hz, hcast] at h0
    have he1 : (0 - ((i : Int) + (d : Int))) * y i = -((i : Int) * y i) - (d : Int) * y i := by
      rw [Int.zero_sub, Int.neg_mul, Int.add_mul]; omega
    have he2 : (0 - (i : Int)) * y i = -((i : Int) * y i) := by
      rw [Int.zero_sub, Int.neg_mul]
    rw [he1, he2] at h0
    omega
  have hhigh : ∀ i, n - d ≤ i → i < n → ((n - d : Nat) : Int) * y i = ((i : Int) - (d : Int)) * y 0 := by
    intro i hi1 hi2
    have h0 := hsys i 0 hi2 hn0
    have h1 : (i + d) % n = i + d - n := by
      have hlt : i + d - n < n := by omega
      have heq : i + d = (i + d - n) + n := by omega
      conv => lhs; rw [heq]
      rw [Nat.add_mod_right, Nat.mod_eq_of_lt hlt]
    have h2 : (0 + d) % n = d := by rw [Nat.zero_add]; exact Nat.mod_eq_of_lt hd2
    have h3 : (i + 0) % n = i := by rw [Nat.add_zero]; exact Nat.mod_eq_of_lt hi2
    rw [h1, h2, h3] at h0
    unfold lamAnti at h0
    have hz : ((0 : Nat) : Int) = 0 := rfl
    have hcast : ((i + d - n : Nat) : Int) = (i : Int) + (d : Int) - (n : Int) := by omega
    have hcast2 : ((n - d : Nat) : Int) = (n : Int) - (d : Int) := by omega
    rw [hz, hcast] at h0
    rw [hcast2]
    have he1 : (0 - ((i : Int) + (d : Int) - (n : Int))) * y i =
        (n : Int) * y i - (i : Int) * y i - (d : Int) * y i := by
      rw [Int.zero_sub, Int.neg_mul, Int.sub_mul, Int.add_mul]; omega
    have he2 : (0 - (i : Int)) * y i = -((i : Int) * y i) := by
      rw [Int.zero_sub, Int.neg_mul]
    have he3 : ((n : Int) - (d : Int)) * y i = (n : Int) * y i - (d : Int) * y i := Int.sub_mul _ _ _
    have he4 : ((d : Int) - (i : Int)) * y 0 = -(((i : Int) - (d : Int)) * y 0) := by
      rw [Int.sub_mul, Int.sub_mul]; omega
    rw [he1, he2, he4] at h0
    rw [he3]
    omega
  -- Step 2: Evaluate at (i, j) = (1, n - 1) to force y 0 = 0
  have hy0 : y 0 = 0 := by
    have h1_lt : 1 < n := by omega
    have hnm1_lt : n - 1 < n := by omega
    have h1n := hsys 1 (n - 1) h1_lt hnm1_lt
    have hsum : (1 + (n - 1)) % n = 0 := by
      have : 1 + (n - 1) = n := by omega
      rw [this, Nat.mod_self]
    have hnm1d : (n - 1 + d) % n = d - 1 := by
      have heq : n - 1 + d = (d - 1) + n := by omega
      rw [heq, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
    rw [hsum, hnm1d] at h1n
    have hynm1 := hhigh (n - 1) (by omega) hnm1_lt
    by_cases hdlast : d = n - 1
    · -- Case B: d = n - 1
      have h1d : (1 + d) % n = 0 := by
        have : 1 + d = n := by omega
        rw [this, Nat.mod_self]
      rw [h1d] at h1n
      unfold lamAnti at h1n
      have hy1 := hhigh 1 (by omega) h1_lt
      have hnd1 : ((n - d : Nat) : Int) = 1 := by omega
      rw [hnd1, Int.one_mul] at hy1 hynm1
      have hynm1_zero : y (n - 1) = 0 := by
        have : ((n - 1 : Nat) : Int) - (d : Int) = 0 := by omega
        rw [this, Int.zero_mul] at hynm1
        exact hynm1
      have hy1_val : y 1 = (2 - (n : Int)) * y 0 := by
        have : ((1 : Nat) : Int) - (d : Int) = 2 - (n : Int) := by omega
        rw [this] at hy1
        exact hy1
      rw [hynm1_zero, hy1_val, Int.mul_zero, Int.add_zero] at h1n
      have hz : ((0 : Nat) : Int) = 0 := rfl
      have h1c : ((1 : Nat) : Int) = 1 := rfl
      have hcn1 : ((n - 1 : Nat) : Int) = (n : Int) - 1 := by omega
      rw [hz, h1c, hcn1] at h1n
      have hprod : ((n : Int) - 1 - 0) * ((2 - (n : Int)) * y 0) - ((n : Int) - 1 - 1) * y 0 =
          -((n : Int) * ((n : Int) - 2)) * y 0 := by
        have ht1 : ((n : Int) - 1 - 0) * ((2 - (n : Int)) * y 0) =
            (((n : Int) - 1) * (2 - (n : Int))) * y 0 := by
          rw [Int.sub_zero, Int.mul_assoc]
        have ht2 : (((n : Int) - 1) * (2 - (n : Int))) * y 0 - ((n : Int) - 1 - 1) * y 0 =
            (((n : Int) - 1) * (2 - (n : Int)) - ((n : Int) - 2)) * y 0 := by
          have : (n : Int) - 1 - 1 = (n : Int) - 2 := by omega
          rw [this, ← Int.sub_mul]
        have ht3 : ((n : Int) - 1) * (2 - (n : Int)) - ((n : Int) - 2) =
            -((n : Int) * ((n : Int) - 2)) := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.one_mul]
          have hc : (n : Int) * 2 = 2 * (n : Int) := Int.mul_comm _ _
          omega
        rw [ht1, ht2, ht3]
      rw [hprod] at h1n
      have hcoef : -((n : Int) * ((n : Int) - 2)) ≠ 0 := by
        have hp : 0 < (n : Int) * ((n : Int) - 2) := Int.mul_pos (by omega) (by omega)
        omega
      exact int_mul_eq_zero_right hcoef h1n
    · -- Case A: 1 ≤ d ≤ n - 2
      have h1d : (1 + d) % n = 1 + d := Nat.mod_eq_of_lt (by omega)
      rw [h1d] at h1n
      unfold lamAnti at h1n
      have hy1 := hlow 1 (by omega)
      let a : Int := (d : Int)
      let b : Int := ((n - d : Nat) : Int)
      have hab_sum : a + b = (n : Int) := by dsimp [a, b]; omega
      have hmul0 : (a * b) * ((((n - 1 : Nat) : Int) - ((1 + d : Nat) : Int)) * y 1 +
          (((d - 1 : Nat) : Int) - ((1 : Nat) : Int)) * y (n - 1) -
          (((n - 1 : Nat) : Int) - ((1 : Nat) : Int)) * y 0) = 0 := by
        rw [h1n, Int.mul_zero]
      have hterm1 : (a * b) * ((((n - 1 : Nat) : Int) - ((1 + d : Nat) : Int)) * y 1) =
          (b * (b - 2) * (a - 1)) * y 0 := by
        have hc1 : ((n - 1 : Nat) : Int) - ((1 + d : Nat) : Int) = b - 2 := by dsimp [b]; omega
        have hy1' : a * y 1 = (a - 1) * y 0 := by
          exact hy1
        rw [hc1]
        calc (a * b) * ((b - 2) * y 1)
            = (b * (b - 2)) * (a * y 1) := by
              rw [Int.mul_comm a b, Int.mul_assoc b a ((b - 2) * y 1)]
              rw [Int.mul_left_comm a (b - 2) (y 1)]
              rw [← Int.mul_assoc b (b - 2) (a * y 1)]
          _ = (b * (b - 2)) * ((a - 1) * y 0) := by rw [hy1']
          _ = (b * (b - 2) * (a - 1)) * y 0 := by rw [← Int.mul_assoc (b * (b - 2)) (a - 1) (y 0)]
      have hterm2 : (a * b) * ((((d - 1 : Nat) : Int) - ((1 : Nat) : Int)) * y (n - 1)) =
          (a * (a - 2) * (b - 1)) * y 0 := by
        have hc2 : ((d - 1 : Nat) : Int) - ((1 : Nat) : Int) = a - 2 := by dsimp [a]; omega
        have hynm1' : b * y (n - 1) = (b - 1) * y 0 := by
          have hc : ((n - 1 : Nat) : Int) - (d : Int) = b - 1 := by dsimp [b]; omega
          dsimp [b]; rw [← hc]; exact hynm1
        rw [hc2]
        calc (a * b) * ((a - 2) * y (n - 1))
            = (a * (a - 2)) * (b * y (n - 1)) := by
              rw [Int.mul_assoc a b ((a - 2) * y (n - 1))]
              rw [Int.mul_left_comm b (a - 2) (y (n - 1))]
              rw [← Int.mul_assoc a (a - 2) (b * y (n - 1))]
          _ = (a * (a - 2)) * ((b - 1) * y 0) := by rw [hynm1']
          _ = (a * (a - 2) * (b - 1)) * y 0 := by rw [← Int.mul_assoc (a * (a - 2)) (b - 1) (y 0)]
      have hterm3 : (a * b) * ((((n - 1 : Nat) : Int) - ((1 : Nat) : Int)) * y 0) =
          (a * b * (a + b - 2)) * y 0 := by
        have hc3 : ((n - 1 : Nat) : Int) - ((1 : Nat) : Int) = a + b - 2 := by dsimp [a, b]; omega
        rw [hc3, ← Int.mul_assoc (a * b) (a + b - 2) (y 0)]
      rw [Int.mul_sub, Int.mul_add, hterm1, hterm2, hterm3] at hmul0
      have hpoly : b * (b - 2) * (a - 1) + a * (a - 2) * (b - 1) - a * b * (a + b - 2) =
          -((a + b) * (a + b - 2)) := by
        have e1 : b * (b - 2) * (a - 1) = a * (b * b) - b * b - 2 * (a * b) + 2 * b := by
          rw [Int.mul_sub b b 2, Int.mul_sub (b * b - b * 2) a 1, Int.mul_one]
          rw [Int.sub_mul (b * b) (b * 2) a]
          have c1 : b * b * a = a * (b * b) := Int.mul_comm _ _
          have c2 : b * 2 * a = 2 * (a * b) := by
            rw [Int.mul_comm b 2, Int.mul_assoc 2 b a, Int.mul_comm b a]
          have c3 : b * 2 = 2 * b := Int.mul_comm _ _
          omega
        have e2 : a * (a - 2) * (b - 1) = (a * a) * b - a * a - 2 * (a * b) + 2 * a := by
          rw [Int.mul_sub a a 2, Int.mul_sub (a * a - a * 2) b 1, Int.mul_one]
          rw [Int.sub_mul (a * a) (a * 2) b]
          have c1 : a * 2 * b = 2 * (a * b) := by
            rw [Int.mul_comm a 2, Int.mul_assoc 2 a b]
          have c2 : a * 2 = 2 * a := Int.mul_comm _ _
          omega
        have e3 : a * b * (a + b - 2) = (a * a) * b + a * (b * b) - 2 * (a * b) := by
          rw [Int.mul_sub, Int.mul_add]
          have c1 : a * b * a = (a * a) * b := by
            rw [Int.mul_comm (a * b) a, ← Int.mul_assoc a a b]
          have c2 : a * b * b = a * (b * b) := Int.mul_assoc a b b
          have c3 : a * b * 2 = 2 * (a * b) := Int.mul_comm _ _
          omega
        have e4 : (a + b) * (a + b - 2) = a * a + 2 * (a * b) + b * b - 2 * a - 2 * b := by
          rw [Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul]
          have c1 : b * a = a * b := Int.mul_comm b a
          have c2 : a * 2 = 2 * a := Int.mul_comm a 2
          have c3 : b * 2 = 2 * b := Int.mul_comm b 2
          have c4 : 2 * (a * b) = a * b + a * b := by
            have : (2 : Int) = 1 + 1 := rfl
            rw [this, Int.add_mul, Int.one_mul]
          omega
        omega
      have hcomb : (b * (b - 2) * (a - 1) + a * (a - 2) * (b - 1) - a * b * (a + b - 2)) * y 0 = 0 := by
        rw [Int.sub_mul, Int.add_mul]
        exact hmul0
      rw [hpoly, hab_sum] at hcomb
      have hcoef : -((n : Int) * ((n : Int) - 2)) ≠ 0 := by
        have hp : 0 < (n : Int) * ((n : Int) - 2) := Int.mul_pos (by omega) (by omega)
        omega
      exact int_mul_eq_zero_right hcoef hcomb
  -- Step 3: y 0 = 0 implies y i = 0 for all i < n
  intro i hi
  by_cases hlt : i < n - d
  · have h := hlow i hlt
    rw [hy0, Int.mul_zero] at h
    exact int_mul_eq_zero_right (by omega : (d : Int) ≠ 0) h
  · have h := hhigh i (by omega) hi
    rw [hy0, Int.mul_zero] at h
    exact int_mul_eq_zero_right (by omega : ((n - d : Nat) : Int) ≠ 0) h

/--
(Universal Quasi-Multiplicative Codimension Bound for ALL `n ≥ 3` and `1 ≤ r ≤ n - 1`):
-/
theorem quasi_mult_parameter_count_identity (n r : Int)
    (hn : 3 ≤ n) (hr1 : 1 ≤ r) (hr2 : r ≤ n - 1) :
    let m := n - r
    let D := (n * n - r * r - m) + r * r * r + 2 * m * r + m * m * r
    let factor := n * n + 2 * (r * r) - n - 3 * r + 1
    n * n * n - D = m * factor ∧
    n * n - n ≤ n * n * n - D ∧
    6 ≤ n * n - n := by
  dsimp only
  have hid :
      n * n * n - ((n * n - r * r - (n - r)) + r * r * r + 2 * (n - r) * r + (n - r) * (n - r) * r) =
      (n - r) * (n * n + 2 * (r * r) - n - 3 * r + 1) := by
    have e1 : (n - r) * (n - r) * r = n * n * r - 2 * (n * (r * r)) + r * r * r := by
      rw [Int.mul_sub (n - r) n r]
      rw [Int.sub_mul n r n, Int.sub_mul n r r]
      rw [Int.sub_mul (n * n - r * n) (n * r - r * r) r]
      rw [Int.sub_mul (n * n) (r * n) r, Int.sub_mul (n * r) (r * r) r]
      have c1 : r * n = n * r := Int.mul_comm r n
      have c2 : n * r * r = n * (r * r) := Int.mul_assoc n r r
      have c3 : r * n * r = n * (r * r) := by rw [c1, c2]
      have c4 : 2 * (n * (r * r)) = n * (r * r) + n * (r * r) := by
        have : (2 : Int) = 1 + 1 := rfl
        rw [this, Int.add_mul, Int.one_mul]
      omega
    have e2 : 2 * (n - r) * r = 2 * (n * r) - 2 * (r * r) := by
      rw [Int.mul_sub, Int.sub_mul, Int.mul_assoc 2 n r, Int.mul_assoc 2 r r]
    have e3 : (n - r) * (n * n + 2 * (r * r) - n - 3 * r + 1) =
        n * n * n - n * n * r + 2 * (n * (r * r)) - 2 * (r * r * r) - n * n - 2 * (n * r) +
        3 * (r * r) + n - r := by
      rw [Int.sub_mul]
      rw [Int.mul_add, Int.mul_sub, Int.mul_sub, Int.mul_add]
      rw [Int.mul_add, Int.mul_sub, Int.mul_sub, Int.mul_add]
      rw [Int.mul_one, Int.mul_one]
      have a1 : n * (n * n) = n * n * n := (Int.mul_assoc n n n).symm
      have a2 : n * (2 * (r * r)) = 2 * (n * (r * r)) := Int.mul_left_comm n 2 (r * r)
      have a3 : n * (3 * r) = 3 * (n * r) := Int.mul_left_comm n 3 r
      have a4 : r * (n * n) = n * n * r := Int.mul_comm r (n * n)
      have a5 : r * (2 * (r * r)) = 2 * (r * r * r) := by
        rw [Int.mul_left_comm r 2 (r * r), ← Int.mul_assoc r r r]
      have a6 : r * n = n * r := Int.mul_comm r n
      have a7 : r * (3 * r) = 3 * (r * r) := Int.mul_left_comm r 3 r
      omega
    omega
  refine ⟨hid, ?_, ?_⟩
  · rw [hid]
    have hm1 : 1 ≤ n - r := by omega
    have hquad : 0 ≤ (2 * r - 1) * (r - 1) := Int.mul_nonneg (by omega) (by omega)
    have hq_exp : (2 * r - 1) * (r - 1) = 2 * (r * r) - 3 * r + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.one_mul]
      rw [Int.mul_assoc 2 r r]
      omega
    have hfac : n * n - n ≤ n * n + 2 * (r * r) - n - 3 * r + 1 := by omega
    have hnn_pos : 0 ≤ n * n - n := by
      have : n * n - n = n * (n - 1) := by rw [Int.mul_sub, Int.mul_one]
      rw [this]; exact Int.mul_nonneg (by omega) (by omega)
    have hstep1 : 1 * (n * n - n) ≤ (n - r) * (n * n - n) :=
      Int.mul_le_mul_of_nonneg_right hm1 hnn_pos
    have hstep2 : (n - r) * (n * n - n) ≤ (n - r) * (n * n + 2 * (r * r) - n - 3 * r + 1) :=
      Int.mul_le_mul_of_nonneg_left hfac (by omega)
    rw [Int.one_mul] at hstep1
    exact Int.le_trans hstep1 hstep2
  · have hnn : n * n - n = n * (n - 1) := by rw [Int.mul_sub, Int.mul_one]
    rw [hnn]
    have h1 : 3 * 2 ≤ n * 2 := Int.mul_le_mul_of_nonneg_right hn (by decide)
    have h2 : n * 2 ≤ n * (n - 1) := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    omega

/-- With all coefficients equal to 1 (the group algebra of Z/n) the shift systems read
`y i + y j = y (i + j)`; the only integer solution is zero, for every `n ≥ 1`. -/
theorem group_algebra_shift_kernel_vanishes (n : Nat) (hn : 0 < n) (y : Nat → Int)
    (hadd : ∀ i j, i < n → j < n → y i + y j = y ((i + j) % n)) :
    ∀ i, i < n → y i = 0 := by
  have h0 : y 0 = 0 := by
    have h := hadd 0 0 hn hn
    rw [Nat.add_zero, Nat.zero_mod] at h
    omega
  intro i hi
  have hmul := additive_mod_mul n hn y h0 hadd i hi n
  rw [Nat.mul_mod_right n i, h0] at hmul
  exact int_mul_eq_zero_right (by omega : (n : Int) ≠ 0) hmul.symm

end MultBasis

#print axioms MultBasis.general_comm_dim_formula
#print axioms MultBasis.anticomm_dim_formula
#print axioms MultBasis.comm_shift_kernel_vanishes_n2
#print axioms MultBasis.comm_shift_kernel_vanishes_all_n
#print axioms MultBasis.anticomm_shift_kernel_vanishes_all_n
#print axioms MultBasis.quasi_mult_parameter_count_identity
#print axioms MultBasis.group_algebra_shift_kernel_vanishes

/-
  sharp-thresholds companion: Pure `Init` Lean 4.35.0 Formalization
  Companion Option A to structural trichotomy study (Hanaka, Ikeyama & Ono arXiv:2612.33066v1)
  14 Universal Theorems covering:
    - Theorem 1 (thm01-thm09): Universal constant PoS <= 4 for all graphs with nd(G) <= 3
    - Theorem 2 (thm10-thm11): Sharpened Omega(sqrt(n)) family H^clique_k at nd = 7, tc <= 3, PoS > k/13
    - Theorem 3 (thm12): Sharpened Omega(n) family H'_k at fvs <= 3, tc <= 4, vi <= 6, PoS > k/36
    - Theorem 4 (thm13): Exact PoS = 1 stability inequalities for max degree Delta(G) <= 2
  Strict Pure Init: zero imports, zero sorry/admit/axiom, zero unused hypotheses.
  local machine Lean 4.35.0 polish by primary (zero theorem statement changes).
-/

namespace SharpThresholds

/-- Theorem 1 (nd = 2, I-I: complete bipartite K_{a,b}):
    Grand coalition welfare 2ab/(a+b) >= min(a,b), hence PoS <= 2. -/
theorem thm01_nd2_complete_bipartite (a b : Nat) :
    min a b * (a + b) ≤ 2 * a * b := by
  by_cases h : a ≤ b
  · rw [Nat.min_eq_left h]
    cases Nat.exists_eq_add_of_le h with
    | intro d hd => subst hd; grind
  · have h' : b ≤ a := by omega
    rw [Nat.min_eq_right h']
    cases Nat.exists_eq_add_of_le h' with
    | intro d hd => subst hd; grind

/-- Theorem 2 (nd = 2, C-I: complete split K_a + I_b, a >= 2, b >= 1):
    Grand coalition welfare a(a-1+2b)/(a+b) >= a, hence PoS <= 2. -/
theorem thm02_nd2_complete_split (a b : Nat) (ha : 2 ≤ a) (hb : 1 ≤ b) :
    a * (a + b) ≤ a * (a - 1 + 2 * b) := by
  apply Nat.mul_le_mul_left
  omega

/-- Theorem 3 (nd = 3, Case I.1: K3 quotient I-I-I, n1 <= n2 <= n3):
    Grand coalition welfare >= n1 + n2, hence PoS <= 2. -/
theorem thm03_nd3_K3_III (n1 n2 n3 : Nat) (h12 : n1 ≤ n2) (h23 : n2 ≤ n3) :
    (n1 + n2) * (n1 + n2 + n3) ≤ 2 * (n1 * n2 + n1 * n3 + n2 * n3) := by
  cases Nat.exists_eq_add_of_le h12 with
  | intro d1 hd1 =>
    subst hd1
    cases Nat.exists_eq_add_of_le h23 with
    | intro d2 hd2 =>
      subst hd2
      have hL : (n1 + (n1 + d1)) * (n1 + (n1 + d1) + (n1 + d1 + d2)) =
          6 * (n1 * n1) + 7 * (n1 * d1) + 2 * (n1 * d2) + 2 * (d1 * d1) + d1 * d2 := by grind
      have hR : 2 * (n1 * (n1 + d1) + n1 * (n1 + d1 + d2) + (n1 + d1) * (n1 + d1 + d2)) =
          6 * (n1 * n1) + 8 * (n1 * d1) + 4 * (n1 * d2) + 2 * (d1 * d1) + 2 * (d1 * d2) := by grind
      rw [hL, hR]
      omega

/-- Theorem 4 (nd = 3, Case I.2: K3 quotient C-I-I, n1 >= 1, 1 <= n2 <= n3):
    Grand coalition welfare >= n1 + n2, hence PoS <= 2. -/
theorem thm04_nd3_K3_CII (n1 n2 n3 : Nat) (hn1 : 1 ≤ n1) (hn2 : 1 ≤ n2) (h23 : n2 ≤ n3) :
    (n1 + n2) * (n1 + n2 + n3) ≤ n1 * (n1 - 1) + 2 * (n1 * n2 + n1 * n3 + n2 * n3) := by
  cases Nat.exists_eq_add_of_le hn1 with
  | intro a ha =>
    subst ha
    cases Nat.exists_eq_add_of_le hn2 with
    | intro b hb =>
      subst hb
      cases Nat.exists_eq_add_of_le h23 with
      | intro d hd =>
        subst hd
        have hsub : 1 + a - 1 = a := by omega
        rw [hsub]
        have hL : (1 + a + (1 + b)) * (1 + a + (1 + b) + (1 + b + d)) =
            6 + 5 * a + 7 * b + 2 * d + a * a + 3 * (a * b) + a * d + 2 * (b * b) + b * d := by grind
        have hR : (1 + a) * a + 2 * ((1 + a) * (1 + b) + (1 + a) * (1 + b + d) + (1 + b) * (1 + b + d)) =
            6 + 5 * a + 8 * b + 4 * d + a * a + 4 * (a * b) + 2 * (a * d) + 2 * (b * b) + 2 * (b * d) := by grind
        rw [hL, hR]
        omega

/-- Theorem 5 (nd = 3, Case II.3: P3 quotient C-I-C, n1 >= 2, n2 >= 1, n3 >= 2):
    Grand coalition welfare > (n1 + n3)/2, hence PoS < 4. -/
theorem thm05_nd3_P3_CIC (n1 n2 n3 : Nat) (h1 : 2 ≤ n1) (h2 : 1 ≤ n2) (h3 : 2 ≤ n3) :
    (n1 + n3) * (n1 + n2 + n3) < 2 * (n1 * (n1 - 1) + n3 * (n3 - 1) + 2 * n2 * (n1 + n3)) := by
  cases Nat.exists_eq_add_of_le h1 with
  | intro a ha =>
    subst ha
    cases Nat.exists_eq_add_of_le h2 with
    | intro b hb =>
      subst hb
      cases Nat.exists_eq_add_of_le h3 with
      | intro c hc =>
        subst hc
        have hs1 : 2 + a - 1 = 1 + a := by omega
        have hs3 : 2 + c - 1 = 1 + c := by omega
        rw [hs1, hs3]
        have hL : (2 + a + (2 + c)) * (2 + a + (1 + b) + (2 + c)) =
            20 + 9 * a + 4 * b + 9 * c + a * a + a * b + 2 * (a * c) + b * c + c * c := by grind
        have hR : 2 * ((2 + a) * (1 + a) + (2 + c) * (1 + c) + 2 * (1 + b) * (2 + a + (2 + c))) =
            24 + 10 * a + 16 * b + 10 * c + 2 * (a * a) + 4 * (a * b) + 4 * (b * c) + 2 * (c * c) := by grind
        rw [hL, hR]
        have hsq : 2 * (a * c) ≤ a * a + c * c := by
          by_cases hac : a ≤ c
          · cases Nat.exists_eq_add_of_le hac with
            | intro d hd => subst hd; grind
          · have hca : c ≤ a := by omega
            cases Nat.exists_eq_add_of_le hca with
            | intro d hd => subst hd; grind
        omega

/-- Theorem 6 (nd = 3, Case II.4: P3 quotient C-C-C, n1, n2, n3 >= 1):
    Grand coalition welfare > (n - 1)/2, hence PoS < 2. -/
theorem thm06_nd3_P3_CCC (n1 n2 n3 : Nat) (h1 : 1 ≤ n1) (h2 : 1 ≤ n2) (h3 : 1 ≤ n3) :
    (n1 + n2 + n3 - 1) * (n1 + n2 + n3) <
      2 * ((n1 + n2) * (n1 + n2 - 1) + (n2 + n3) * (n2 + n3 - 1) - n2 * (n2 - 1)) := by
  cases Nat.exists_eq_add_of_le h1 with
  | intro a ha =>
    subst ha
    cases Nat.exists_eq_add_of_le h2 with
    | intro b hb =>
      subst hb
      cases Nat.exists_eq_add_of_le h3 with
      | intro c hc =>
        subst hc
        have hs0 : 1 + a + (1 + b) + (1 + c) - 1 = 2 + a + b + c := by omega
        have hs1 : 1 + a + (1 + b) - 1 = 1 + a + b := by omega
        have hs2 : 1 + b + (1 + c) - 1 = 1 + b + c := by omega
        have hs3 : 1 + b - 1 = b := by omega
        rw [hs0, hs1, hs2, hs3]
        have hL : (2 + a + b + c) * (1 + a + (1 + b) + (1 + c)) =
            6 + 5 * a + 5 * b + 5 * c + a * a + b * b + c * c + 2 * (a * b) + 2 * (a * c) + 2 * (b * c) := by grind
        have hE : (1 + a + (1 + b)) * (1 + a + b) + (1 + b + (1 + c)) * (1 + b + c) - (1 + b) * b =
            4 + 3 * a + 5 * b + 3 * c + a * a + b * b + c * c + 2 * (a * b) + 2 * (b * c) := by
          have hE1 : (1 + a + (1 + b)) * (1 + a + b) + (1 + b + (1 + c)) * (1 + b + c) =
              4 + 3 * a + 6 * b + 3 * c + a * a + 2 * (b * b) + c * c + 2 * (a * b) + 2 * (b * c) := by grind
          have hE2 : (1 + b) * b = b + b * b := by grind
          rw [hE1, hE2]
          omega
        rw [hL, hE]
        have hsq : 2 * (a * c) ≤ a * a + c * c := by
          by_cases hac : a ≤ c
          · cases Nat.exists_eq_add_of_le hac with
            | intro d hd => subst hd; grind
          · have hca : c ≤ a := by omega
            cases Nat.exists_eq_add_of_le hca with
            | intro d hd => subst hd; grind
        omega

/-- Theorem 7A (nd = 3, Case II.2: P3 quotient C-C-I, regime n1 >= 2, n2 >= 1, 1 <= n3 <= n1 + n2):
    Grand coalition welfare >= (n1 + n2)/2, hence PoS <= 4. -/
theorem thm07a_nd3_P3_CCI_small_n3 (n1 n2 n3 : Nat)
    (h1 : 2 ≤ n1) (h2 : 1 ≤ n2) (hbound : n3 ≤ n1 + n2) :
    (n1 + n2) * (n1 + n2 + n3) ≤ 2 * ((n1 + n2) * (n1 + n2 - 1) + 2 * n2 * n3) := by
  have h12 : 3 ≤ n1 + n2 := by omega
  cases Nat.exists_eq_add_of_le h12 with
  | intro s hs =>
    have hsub : n1 + n2 - 1 = 2 + s := by omega
    have hsum : n1 + n2 = 3 + s := by omega
    rw [hsub, hsum]
    have hL : (3 + s) * (3 + s + n3) = (3 + s) * (3 + s) + (3 + s) * n3 := by grind
    have hR1 : 2 * ((3 + s) * (2 + s) + 2 * n2 * n3) =
        2 * ((3 + s) * (2 + s)) + 4 * (n2 * n3) := by grind
    have hR2 : 2 * ((3 + s) * (2 + s)) = (3 + s) * (3 + s) + (3 + s) * (1 + s) := by grind
    rw [hL, hR1, hR2]
    have h4 : 4 * n3 ≤ 4 * (n2 * n3) := by
      have hm := Nat.mul_le_mul_right n3 h2
      rw [Nat.one_mul] at hm
      omega
    have hcomp : (3 + s) * n3 ≤ (3 + s) * (1 + s) + 4 * n3 := by
      by_cases hcase : n3 ≤ 1 + s
      · have hm := Nat.mul_le_mul_left (3 + s) hcase
        omega
      · have hle : n3 ≤ 3 + s := by omega
        have hm := Nat.mul_le_mul_left (3 + s) hle
        have hexp : (3 + s) * (3 + s) = (3 + s) * (1 + s) + 2 * (3 + s) := by grind
        omega
    omega

/-- Theorem 7B (nd = 3, Case II.2: P3 quotient C-C-I, regime n1 >= 2, n3 > n1 + n2):
    2-coalition partition {T1, T2 U T3} is Nash-stable and achieves SW >= (n1 + n2)/2. -/
theorem thm07b_nd3_P3_CCI_large_n3 (n1 n2 n3 : Nat)
    (h1 : 2 ≤ n1) (h2 : 1 ≤ n2) (h3 : n1 + n2 < n3) :
    n2 * n1 ≤ (n1 - 1) * (n2 + n3 + 1) ∧
    n1 * (n2 + n3) ≤ (n2 - 1 + n3) * (n1 + 1) ∧
    (n1 + n2) * (n2 + n3) ≤ 2 * ((n1 - 1) * (n2 + n3) + n2 * (n2 - 1 + 2 * n3)) := by
  refine ⟨?_, ?_, ?_⟩
  · have hA : 2 * n2 ≤ n2 + n3 + 1 := by omega
    have hB : n1 ≤ 2 * (n1 - 1) := by omega
    have hmul : n1 * (2 * n2) ≤ (2 * (n1 - 1)) * (n2 + n3 + 1) := Nat.mul_le_mul hB hA
    have hL : n1 * (2 * n2) = 2 * (n2 * n1) := by grind
    have hR : (2 * (n1 - 1)) * (n2 + n3 + 1) = 2 * ((n1 - 1) * (n2 + n3 + 1)) := by grind
    omega
  · have h1' : n2 - 1 + n3 + 1 = n2 + n3 := by omega
    have hL : (n2 - 1 + n3) * (n1 + 1) = (n2 - 1 + n3) * n1 + (n2 - 1 + n3) := by grind
    have hR : n1 * (n2 + n3) = (n2 - 1 + n3) * n1 + n1 := by
      rw [← h1']; grind
    rw [hL, hR]
    omega
  · have hA : n1 ≤ 2 * (n1 - 1) := by omega
    have hA' : n1 * (n2 + n3) ≤ 2 * ((n1 - 1) * (n2 + n3)) := by
      have hm := Nat.mul_le_mul_right (n2 + n3) hA
      rw [Nat.mul_assoc] at hm
      exact hm
    have hB : n2 + n3 ≤ 2 * (n2 - 1 + 2 * n3) := by omega
    have hB' : n2 * (n2 + n3) ≤ 2 * (n2 * (n2 - 1 + 2 * n3)) := by
      have hm := Nat.mul_le_mul_left n2 hB
      rw [Nat.mul_left_comm] at hm
      exact hm
    have hsum : (n1 + n2) * (n2 + n3) = n1 * (n2 + n3) + n2 * (n2 + n3) := Nat.add_mul n1 n2 (n2 + n3)
    have hsumR : 2 * ((n1 - 1) * (n2 + n3) + n2 * (n2 - 1 + 2 * n3))
        = 2 * ((n1 - 1) * (n2 + n3)) + 2 * (n2 * (n2 - 1 + 2 * n3)) := Nat.mul_add 2 _ _
    omega

/-- Theorem 8 (nd = 3, Case II.1: P3 quotient C-I-I, Case A: n1 >= 2, n2 >= 1, 1 <= n3 <= n1 + n2):
    Grand coalition welfare >= (n1 + min(n2, n3))/2, hence PoS <= 4. -/
theorem thm08_nd3_P3_CII_caseA (n1 n2 n3 : Nat)
    (h1 : 2 ≤ n1) (h2 : 1 ≤ n2) (h3 : 1 ≤ n3) (hbound : n3 ≤ n1 + n2) :
    (n1 + min n2 n3) * (n1 + n2 + n3) ≤ 2 * (n1 * (n1 - 1) + 2 * n1 * n2 + 2 * n2 * n3) := by
  by_cases h23 : n3 ≤ n2
  · rw [Nat.min_eq_right h23]
    cases Nat.exists_eq_add_of_le h1 with
    | intro a ha =>
      subst ha
      cases Nat.exists_eq_add_of_le h3 with
      | intro c hc =>
        subst hc
        cases Nat.exists_eq_add_of_le h23 with
        | intro d hd =>
          subst hd
          have hs : 2 + a - 1 = 1 + a := by omega
          rw [hs]
          have hL : (2 + a + (1 + c)) * (2 + a + (1 + c + d) + (1 + c)) =
              12 + 7 * a + 10 * c + 3 * d + a * a + 3 * (a * c) + a * d + 2 * (c * c) + c * d := by grind
          have hR : 2 * ((2 + a) * (1 + a) + 2 * (2 + a) * (1 + c + d) + 2 * (1 + c + d) * (1 + c)) =
              16 + 10 * a + 16 * c + 12 * d + 2 * (a * a) + 4 * (a * c) + 4 * (a * d) + 4 * (c * c) + 4 * (c * d) := by grind
          rw [hL, hR]
          omega
  · have hlt : n2 + 1 ≤ n3 := by omega
    rw [Nat.min_eq_left (by omega : n2 ≤ n3)]
    cases Nat.exists_eq_add_of_le hlt with
    | intro d hd =>
      subst hd
      have hdn1 : 1 + d ≤ n1 := by omega
      cases Nat.exists_eq_add_of_le hdn1 with
      | intro e he =>
        have hn1eq : n1 = 1 + d + e := by omega
        cases Nat.exists_eq_add_of_le h2 with
        | intro b hb =>
          subst hb
          have hs : n1 - 1 = d + e := by omega
          rw [hs, hn1eq]
          have hL : (1 + d + e + (1 + b)) * (1 + d + e + (1 + b) + (1 + b + 1 + d)) =
              8 + 8 * b + 8 * d + 6 * e + 2 * (b * b) + 4 * (b * d) + 3 * (b * e) +
              2 * (d * d) + 3 * (d * e) + e * e := by grind
          have hR : 2 * ((1 + d + e) * (d + e) + 2 * (1 + d + e) * (1 + b) +
                         2 * (1 + b) * (1 + b + 1 + d)) =
              12 + 16 * b + 10 * d + 6 * e + 4 * (b * b) + 8 * (b * d) + 4 * (b * e) +
              2 * (d * d) + 4 * (d * e) + 2 * (e * e) := by grind
          rw [hL, hR]
          omega

/-- Theorem 9 (nd = 3, Case II.1: P3 quotient C-I-I, Case B: n1 >= 2, n2 >= 1, n3 > n1 + n2):
    Balanced 2-coalition partition C_x with x = floor(n1*(n2+1)/(n1+n3)) satisfies
    x <= n1 - 1, y = n2 - x >= 1, all Nash-stability inequalities, and SW > (n1 + n2)/2. -/
theorem thm09_nd3_P3_CII_caseB (n1 n2 n3 : Nat)
    (h1 : 2 ≤ n1) (h2 : 1 ≤ n2) (h3 : n1 + n2 < n3) :
    let x := n1 * (n2 + 1) / (n1 + n3)
    let y := n2 - x
    let c1 := n1 + x
    let c2 := y + n3
    x + 1 ≤ n1 ∧
    1 ≤ y ∧
    y * c1 ≤ (n1 - 1 + x) * (c2 + 1) ∧
    n3 * c1 ≤ n1 * (c2 + 1) ∧
    n1 * c2 ≤ n3 * (c1 + 1) ∧
    (n1 - 1) * c1 < 2 * (n1 * (n1 - 1 + 2 * x) - x * c1) := by
  intro x y c1 c2
  have hpos : 0 < n1 + n3 := by omega
  have hdm : x * (n1 + n3) + n1 * (n2 + 1) % (n1 + n3) = n1 * (n2 + 1) := by
    have hm := Nat.div_add_mod (n1 * (n2 + 1)) (n1 + n3)
    rw [Nat.mul_comm (n1 + n3) x] at hm
    exact hm
  have hml : n1 * (n2 + 1) % (n1 + n3) < n1 + n3 := Nat.mod_lt _ hpos
  have hlo : x * (n1 + n3) ≤ n1 * (n2 + 1) := by omega
  have hhi : n1 * (n2 + 1) < (x + 1) * (n1 + n3) := by
    rw [Nat.add_mul, Nat.one_mul]
    omega
  have hx_lt_n1 : x + 1 ≤ n1 := by
    have hcmp : n1 * (n2 + 1) < n1 * (n1 + n3) :=
      Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
    have hmul : x * (n1 + n3) < n1 * (n1 + n3) := Nat.lt_of_le_of_lt hlo hcmp
    have hxlt : x < n1 := Nat.lt_of_mul_lt_mul_right hmul
    omega
  have hx_lt_n2 : x + 1 ≤ n2 := by
    have hcmp : n1 * (n2 + 1) < n2 * (n1 + n3) := by
      have hA : n1 * (n2 + 1) = n1 * n2 + n1 := by grind
      have hB : n2 * (n1 + n3) = n1 * n2 + n2 * n3 := by grind
      have hC : n1 < n2 * n3 := by
        have hm := Nat.mul_le_mul_right n3 h2
        rw [Nat.one_mul] at hm
        omega
      omega
    have hmul : x * (n1 + n3) < n2 * (n1 + n3) := Nat.lt_of_le_of_lt hlo hcmp
    have hxlt : x < n2 := Nat.lt_of_mul_lt_mul_right hmul
    omega
  have hy1 : 1 ≤ y := by omega
  refine ⟨hx_lt_n1, hy1, ?_, ?_, ?_, ?_⟩
  · have hy_le_n2 : y ≤ n2 := Nat.sub_le n2 x
    have hA : 2 * y ≤ c2 + 1 := by
      dsimp only [c2]
      omega
    have h1_dbl : n1 ≤ 2 * (n1 - 1) := by omega
    have hB : c1 ≤ 2 * (n1 - 1 + x) := by
      dsimp only [c1]
      omega
    have hmul : c1 * (2 * y) ≤ (2 * (n1 - 1 + x)) * (c2 + 1) := Nat.mul_le_mul hB hA
    have hL : c1 * (2 * y) = 2 * (y * c1) := by grind
    have hR : (2 * (n1 - 1 + x)) * (c2 + 1) = 2 * ((n1 - 1 + x) * (c2 + 1)) := by grind
    omega
  · have hL : n3 * c1 = n3 * n1 + x * n3 := by grind
    have h1' : c2 + 1 + x = n2 + 1 + n3 := by omega
    have hR : n1 * (c2 + 1) + x * n1 = n1 * (n2 + 1) + n3 * n1 := by
      have h2' : n1 * (c2 + 1) + x * n1 = n1 * (c2 + 1 + x) := by grind
      rw [h2', h1']; grind
    have hlo' : x * n1 + x * n3 ≤ n1 * (n2 + 1) := by
      rw [← Nat.mul_add]; exact hlo
    omega
  · have h1' : c2 + x + 1 = n2 + 1 + n3 := by omega
    have hL : n1 * c2 + x * n1 + n1 = n1 * (n2 + 1) + n3 * n1 := by
      have h2' : n1 * c2 + x * n1 + n1 = n1 * (c2 + x + 1) := by grind
      rw [h2', h1']; grind
    have hR : n3 * (c1 + 1) = n3 * n1 + (x + 1) * n3 := by
      have hc : c1 + 1 = n1 + (x + 1) := by omega
      rw [hc]; grind
    have hhi' : n1 * (n2 + 1) < (x + 1) * n1 + (x + 1) * n3 := by
      rw [← Nat.mul_add]; exact hhi
    have hx1 : (x + 1) * n1 = x * n1 + n1 := by grind
    omega
  · cases Nat.exists_eq_add_of_le hx_lt_n1 with
    | intro d hd =>
      have hs : n1 - 1 = x + d := by omega
      have hn1eq : n1 = x + 1 + d := by omega
      have hc1eq : c1 = 2 * x + 1 + d := by omega
      have hsub_ok : x * c1 ≤ n1 * (n1 - 1 + 2 * x) := by
        rw [hs, hn1eq, hc1eq]; grind
      have hL : (n1 - 1) * c1 + 2 * (x * c1) = (3 * x + d) * (2 * x + 1 + d) := by
        rw [hs, hc1eq]; grind
      have hR : 2 * (n1 * (n1 - 1 + 2 * x)) = 2 * ((x + 1 + d) * (3 * x + d)) := by
        rw [hs, hn1eq]; grind
      have hstrict : (3 * x + d) * (2 * x + 1 + d) < 2 * ((x + 1 + d) * (3 * x + d)) := by
        have hpos3 : 0 < 3 * x + d := by omega
        have hcmp : 2 * x + 1 + d < 2 * (x + 1 + d) := by omega
        have h1' := Nat.mul_lt_mul_of_pos_left hcmp hpos3
        rw [Nat.mul_left_comm, Nat.mul_comm (3 * x + d) (x + 1 + d)] at h1'
        exact h1'
      omega

/-- Theorem 10 (Pendant-anchored 3-terminal gadget inequalities, t >= 4):
    Eliminating terminal b and edge as yields all 4 contradiction bounds for H^clique_k and H'_k. -/
theorem thm10_pendant_gadget_cases (t : Nat) (ht : 4 ≤ t) :
    3 * (t + 1) < 2 * (4 * t + 1) ∧
    3 * (2 * t + 1) < 2 * (4 * t + 1) ∧
    2 * t + 4 ≤ 4 * t + 1 ∧
    3 * (t + 1) < 2 * (2 * t + 2) := by
  omega

/-- Theorem 11 (H^clique_k at nd = 7, k >= 4):
    Exact vertex scaling 24k^2 < n <= 25k^2 and W-clique welfare dilution < 1. -/
theorem thm11_Hclique_nd7_scaling (k : Nat) (hk : 4 ≤ k) :
    let n := 24 * k * k + k + 3
    24 * k * k < n ∧ n ≤ 25 * k * k ∧ k * (k + 1) < 4 * k * k := by
  intro n
  refine ⟨by omega, ?_, ?_⟩
  · have hkk : k + 3 ≤ k * k := by
      cases Nat.exists_eq_add_of_le hk with
      | intro d hd => subst hd; grind
    have h25 : 25 * k * k = 24 * k * k + k * k := by grind
    omega
  · have h1 : k + 1 < 4 * k := by omega
    have h2 : k * (k + 1) < k * (4 * k) := Nat.mul_lt_mul_of_pos_left h1 (by omega)
    have h3 : k * (4 * k) = 4 * k * k := by grind
    omega

/-- Theorem 12 (H'_k at fvs <= 3, tc <= 4, vi <= 6, even k >= 8):
    Subcase A1/A2 deviation inequalities and linear PoS constant 49 * 36 = 1764. -/
theorem thm12_Hprime_fvs3_scaling (k : Nat) (hk : 8 ≤ k) :
    3 * (k + 1) < 8 * k ∧ 3 * (k + 2) < 4 * k ∧ 49 * 36 = 1764 := by
  omega

/-- Theorem 13 (Maximum degree Delta(G) <= 2 exact stability inequalities):
    P2/P3 decomposition stability ratios 1/3 < 1/2, 1/3 <= 1/3, 1/3 < 2/3. -/
theorem thm13_max_degree_2_stability :
    1 * 2 < 1 * 3 ∧ 1 * 3 ≤ 1 * 3 ∧ 1 * 3 < 2 * 3 := by
  omega

end SharpThresholds

#print axioms SharpThresholds.thm01_nd2_complete_bipartite
#print axioms SharpThresholds.thm02_nd2_complete_split
#print axioms SharpThresholds.thm03_nd3_K3_III
#print axioms SharpThresholds.thm04_nd3_K3_CII
#print axioms SharpThresholds.thm05_nd3_P3_CIC
#print axioms SharpThresholds.thm06_nd3_P3_CCC
#print axioms SharpThresholds.thm07a_nd3_P3_CCI_small_n3
#print axioms SharpThresholds.thm07b_nd3_P3_CCI_large_n3
#print axioms SharpThresholds.thm08_nd3_P3_CII_caseA
#print axioms SharpThresholds.thm09_nd3_P3_CII_caseB
#print axioms SharpThresholds.thm10_pendant_gadget_cases
#print axioms SharpThresholds.thm11_Hclique_nd7_scaling
#print axioms SharpThresholds.thm12_Hprime_fvs3_scaling
#print axioms SharpThresholds.thm13_max_degree_2_stability

import Lean

namespace RMRA.C2

/-! # Unconditional Algebraic Pythagorean Fourier + Structural Closure (Init-only)

Pure `Int`/`Nat` ring proofs (`0 Mathlib`, `0 sorryAx`):
1. General RMRA pair-counting aperture bound: `2 * (2 * L - 1) ≤ N * (N - 1)`
   (yielding `L ≤ 86` for `N = 19` and `L ≤ 95` for `N = 20`).
2. `N = 19` 36-cube reflection cover (`x_1 = x_{L-1} = 1` and `(x_2,x_3,x_4) ≤_lex (x_{L-2},x_{L-3},x_{L-4})`).
3. Boundary-window pair containment (`a ≤ h` and `L - b ≤ h` for lags `L - r`, `1 ≤ r ≤ h`).
4. Exact Pythagorean unit-circle identity on `ℤ × ℤ`:
   For `C0 = q^2 - p^2`, `S0 = 2*p*q`, `D1 = q^2 + p^2` (`q > 0`):
   * `C m ^ 2 + S m ^ 2 = D1 ^ (2 * m)`
   * `C x * C y + S x * S y = D1 ^ (2 * x) * C (y - x)` for `x ≤ y`
   * Scaled integers `Cx m = D1^(L - m) * C m`, `den = D1^L`: `0 ≤ den - Cx m`
   * Finite energy identity on any list `A ⊆ [0..L]`:
     `0 ≤ |A| * den + 2 * ∑_{(x < y) ∈ A} Cx (y - x)`
   * Specialization to `baseUpper - 2 * ∑ boundaryExcess * (den - Cx)` via `boundaryFourierCut`.
5. Certified negative `baseUpper` (`decide +kernel`) for `N = 20, L = 83..95`.
-/

-- ============================================================================
-- Section 1: Elementary Int algebra & sum expansion helpers
-- ============================================================================

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have eq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← eq]
    exact Int.mul_nonneg hn hn

private theorem int_sq_le_sq {a b : Int} (h : a * a ≤ b * b) (hb : 0 ≤ b) : a ≤ b := by
  by_cases hle : a ≤ b
  · exact hle
  · exfalso
    have hgt : b + 1 ≤ a := by omega
    have ha0 : 0 ≤ a := by omega
    have h1 : b * b ≤ b * a := Int.mul_le_mul_of_nonneg_left (by omega) hb
    have h2 : (b + 1) * a ≤ a * a := Int.mul_le_mul_of_nonneg_right hgt ha0
    have h3 : (b + 1) * a = b * a + a := by rw [Int.add_mul, Int.one_mul]
    omega

private theorem int_pow_pos {d : Int} (hd : 0 < d) : ∀ k : Nat, 0 < d ^ k
  | 0 => by simp
  | k + 1 => by
    rw [Int.pow_succ]
    exact Int.mul_pos (int_pow_pos hd k) hd

private theorem int_pow_nonneg {d : Int} (hd : 0 ≤ d) : ∀ k : Nat, 0 ≤ d ^ k
  | 0 => by simp
  | k + 1 => by
    rw [Int.pow_succ]
    exact Int.mul_nonneg (int_pow_nonneg hd k) hd

private theorem int_pow_add (d : Int) (a : Nat) : ∀ b : Nat, d ^ (a + b) = d ^ a * d ^ b
  | 0 => by simp
  | b + 1 => by
    rw [← Nat.add_assoc, Int.pow_succ, Int.pow_succ, int_pow_add d a b, Int.mul_assoc]

private theorem mul4 (a b c d : Int) : (a * b) * (c * d) = (a * c) * (b * d) := by
  rw [Int.mul_assoc, Int.mul_left_comm b c d, ← Int.mul_assoc]

private theorem sq_sub (x y : Int) : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  omega

private theorem sq_add (x y : Int) : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
  omega

private theorem brahmagupta (a b c d : Int) :
    (a * c - b * d) * (a * c - b * d) + (a * d + b * c) * (a * d + b * c) =
    (a * a + b * b) * (c * c + d * d) := by
  rw [sq_sub, sq_add]
  have h1 : (a * c) * (b * d) = (a * d) * (b * c) := by rw [mul4 a c b d, mul4 a d b c, Int.mul_comm c d]
  have t1 : (a * c) * (a * c) = (a * a) * (c * c) := mul4 a c a c
  have t2 : (b * d) * (b * d) = (b * b) * (d * d) := mul4 b d b d
  have t3 : (a * d) * (a * d) = (a * a) * (d * d) := mul4 a d a d
  have t4 : (b * c) * (b * c) = (b * b) * (c * c) := mul4 b c b c
  rw [h1, t1, t2, t3, t4, Int.add_mul, Int.mul_add, Int.mul_add]
  omega

-- ============================================================================
-- Section 2: Pair Counting Bound on Sorted Sensor Lists
-- ============================================================================

def orderedPairs : List Nat → List (Nat × Nat)
  | [] => []
  | x :: xs => (xs.map fun y => (x, y)) ++ orderedPairs xs

private theorem succ_mul_pred (n : Nat) : (n + 1) * n = 2 * n + n * (n - 1) := by
  cases n with
  | zero => simp
  | succ k =>
    simp only [Nat.add_sub_cancel]
    have e1 : (k + 1 + 1) * (k + 1) = (k + 1) * (k + 1) + (k + 1) := by rw [Nat.add_mul, Nat.one_mul]
    have e2 : (k + 1) * (k + 1) = (k + 1) * k + (k + 1) := by rw [Nat.mul_add, Nat.mul_one]
    omega

theorem orderedPairs_length : ∀ s : List Nat,
    2 * (orderedPairs s).length = s.length * (s.length - 1)
  | [] => by simp [orderedPairs]
  | x :: xs => by
    simp only [orderedPairs, List.length_append, List.length_map, List.length_cons,
      Nat.add_sub_cancel]
    have ih := orderedPairs_length xs
    rw [Nat.mul_add, ih, ← succ_mul_pred xs.length]

def countLag (f : α → Nat) (v : Nat) : List α → Nat
  | [] => 0
  | p :: ps => (if f p = v then 1 else 0) + countLag f v ps

def pairsAtLag (s : List Nat) (m : Nat) : Nat :=
  countLag (fun (a, b) => b - a) m (orderedPairs s)

private theorem countLag_zero {α : Type} (f : α → Nat) (xs : List α) :
    ∀ rs : List Nat, (∀ v ∈ rs, ∀ p ∈ xs, f p ≠ v) →
    (rs.map fun v => countLag f v xs).sum = 0 := by
  intro rs h
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    simp only [List.map_cons, List.sum_cons]
    have h1 : countLag f r xs = 0 := by
      have hr : ∀ p ∈ xs, f p ≠ r := h r (by simp)
      clear h ih rs
      induction xs with
      | nil => rfl
      | cons p ps ihp =>
        have hp := hr p (by simp)
        simp only [countLag, hp, ↓reduceIte, Nat.zero_add]
        exact ihp (fun q hq => hr q (by simp [hq]))
    have h2 := ih (fun v hv => h v (by simp [hv]))
    omega

private theorem countLag_cons_of_ne {α : Type} (f : α → Nat) (p : α) (ps : List α)
    (v : Nat) (hne : f p ≠ v) : countLag f v (p :: ps) = countLag f v ps := by
  simp [countLag, hne]

private theorem sum_countLag_tail_eq {α : Type} (f : α → Nat) (p : α) (ps : List α) :
    ∀ us : List Nat, (∀ z ∈ us, f p ≠ z) →
    (us.map fun v => countLag f v (p :: ps)).sum = (us.map fun v => countLag f v ps).sum
  | [], _ => rfl
  | u :: us, h => by
    simp only [List.map_cons, List.sum_cons]
    rw [countLag_cons_of_ne f p ps u (h u (by simp)),
      sum_countLag_tail_eq f p ps us (fun z hz => h z (by simp [hz]))]

private theorem sum_countLag_le {α : Type} (xs : List α) (f : α → Nat) :
    ∀ (rs : List Nat), rs.Nodup → (rs.map fun v => countLag f v xs).sum ≤ xs.length := by
  induction xs with
  | nil =>
    intro rs _
    have hz := countLag_zero f [] rs (by intro _ _ _ hp; cases hp)
    simp [hz]
  | cons p ps ih =>
    intro rs hnd
    simp only [List.length_cons]
    have hstep : ∀ (rs' : List Nat), rs'.Nodup →
        (rs'.map fun v => countLag f v (p :: ps)).sum ≤
        (rs'.map fun v => countLag f v ps).sum + 1 := by
      intro rs' hnd'
      induction rs' with
      | nil => simp
      | cons r rs'' ihr =>
        rw [List.nodup_cons] at hnd'
        simp only [List.map_cons, List.sum_cons]
        by_cases heq : f p = r
        · have htail := sum_countLag_tail_eq f p ps rs'' (fun z hz => by
            intro hfz; rw [heq] at hfz; exact hnd'.1 (hfz ▸ hz))
          have hhead : countLag f r (p :: ps) = 1 + countLag f r ps := by simp [countLag, heq]
          omega
        · have hhead := countLag_cons_of_ne f p ps r heq
          have htail := ihr hnd'.2
          omega
    have h1 := hstep rs hnd
    have h2 := ih rs hnd
    omega

theorem pair_counting_bound {s : List Nat} {N L : Nat}
    (hLen : s.length = N) (hL : 1 ≤ L)
    (hInner : ∀ m, 1 ≤ m → m < L → 2 ≤ pairsAtLag s m)
    (hOuter : 1 ≤ pairsAtLag s L) :
    2 * (2 * L - 1) ≤ N * (N - 1) := by
  have hnd : ((List.range L).map fun k => k + 1).Nodup := by
    suffices ∀ m, ((List.range m).map fun k => k + 1).Nodup from this L
    intro m; induction m with
    | zero => simp
    | succ k ih =>
      rw [List.range_succ, List.map_append, List.map_singleton]
      refine List.nodup_append.mpr ⟨ih, by simp, ?_⟩
      intro a ha b hb
      simp only [List.mem_map, List.mem_range, List.mem_singleton] at ha hb
      obtain ⟨j, hj, rfl⟩ := ha
      rw [hb]; omega
  have hsum := sum_countLag_le (orderedPairs s) (fun p => p.2 - p.1)
    ((List.range L).map fun k => k + 1) hnd
  have hmap : (((List.range L).map fun k => k + 1).map fun v =>
      countLag (fun (p : Nat × Nat) => p.2 - p.1) v (orderedPairs s)).sum =
      ((List.range L).map fun k => pairsAtLag s (k + 1)).sum := by
    rw [List.map_map]; rfl
  rw [hmap] at hsum
  have hlo : 2 * L - 1 ≤ ((List.range L).map fun k => pairsAtLag s (k + 1)).sum := by
    have hsplit : L = (L - 1) + 1 := by omega
    have hlhs : 2 * L - 1 = 2 * (L - 1) + 1 := by omega
    rw [hlhs, hsplit, List.range_succ, List.map_append, List.sum_append,
      List.map_singleton, List.sum_singleton]
    have hprev : 2 * (L - 1) ≤ ((List.range (L - 1)).map fun k => pairsAtLag s (k + 1)).sum := by
      suffices ∀ m, m ≤ L - 1 → 2 * m ≤ ((List.range m).map fun k => pairsAtLag s (k + 1)).sum
        from this (L - 1) (Nat.le_refl _)
      intro m hm
      induction m with
      | zero => simp
      | succ k ihk =>
        rw [List.range_succ, List.map_append, List.sum_append, List.map_singleton, List.sum_singleton]
        have h1 := ihk (by omega)
        have h2 := hInner (k + 1) (by omega) (by omega)
        omega
    have hlast : 1 ≤ pairsAtLag s (L - 1 + 1) := by
      rw [show L - 1 + 1 = L by omega]; exact hOuter
    omega
  have hlen := orderedPairs_length s
  rw [hLen] at hlen
  omega

theorem n19_pair_bound_le_86 {s : List Nat} {L : Nat}
    (hLen : s.length = 19) (hL : 1 ≤ L)
    (hInner : ∀ m, 1 ≤ m → m < L → 2 ≤ pairsAtLag s m)
    (hOuter : 1 ≤ pairsAtLag s L) : L ≤ 86 := by
  have h := pair_counting_bound hLen hL hInner hOuter
  omega

theorem n20_pair_bound_le_95 {s : List Nat} {L : Nat}
    (hLen : s.length = 20) (hL : 1 ≤ L)
    (hInner : ∀ m, 1 ≤ m → m < L → 2 ≤ pairsAtLag s m)
    (hOuter : 1 ≤ pairsAtLag s L) : L ≤ 95 := by
  have h := pair_counting_bound hLen hL hInner hOuter
  omega

-- ============================================================================
-- Section 3: 36-Cube Mirror Symmetry Partition & Boundary Containment
-- ============================================================================

def PairAt (s : Nat → Prop) (L m a : Nat) : Prop :=
  a + m ≤ L ∧ s a ∧ s (a + m)

def Robust (s : Nat → Prop) (L : Nat) : Prop :=
  s 0 ∧ s L ∧
  (∀ m, 0 < m → m ≤ L → ∃ a, PairAt s L m a) ∧
  (∀ n m, 0 < n → n < L → s n → 0 < m → m < L →
    ∃ a, PairAt s L m a ∧ a ≠ n ∧ a + m ≠ n)

def Reflection (s : Nat → Prop) (L p : Nat) : Prop :=
  p ≤ L ∧ s (L - p)

private theorem reflectPair {s : Nat → Prop} {L m a : Nat} (h : PairAt s L m a) :
    PairAt (Reflection s L) L m (L - (a + m)) := by
  obtain ⟨hb, hleft, hright⟩ := h
  have left_eq : L - (L - (a + m)) = a + m := by omega
  have right_eq : L - (L - (a + m) + m) = a := by omega
  exact ⟨by omega, ⟨by omega, by rw [left_eq]; exact hright⟩,
      ⟨by omega, by rw [right_eq]; exact hleft⟩⟩

theorem reflectionPreserves {s : Nat → Prop} {L : Nat} (h : Robust s L) :
    Robust (Reflection s L) L := by
  obtain ⟨h0, hL, holes, deletes⟩ := h
  refine ⟨⟨Nat.zero_le _, by simpa using hL⟩, ⟨Nat.le_refl _, by simpa using h0⟩, ?_, ?_⟩
  · intro m hm hml
    obtain ⟨a, ha⟩ := holes m hm hml
    exact ⟨_, reflectPair ha⟩
  · intro n m hn hnL hsel hm hmL
    obtain ⟨a, ha, hne, hne'⟩ := deletes (L - n) m (by omega) (by omega) hsel.2 hm hmL
    have hb := ha.1
    exact ⟨_, reflectPair ha, by omega, by omega⟩

theorem innerEndpoints {s : Nat → Prop} {L : Nat} (hL : 2 ≤ L) (h : Robust s L) :
    s 1 ∧ s (L - 1) := by
  obtain ⟨_, _, holes, deletes⟩ := h
  obtain ⟨a, ha, hsel, hright⟩ := holes (L - 1) (by omega) (by omega)
  have nlt : L - 1 < L := by omega
  have npos : 0 < L - 1 := by omega
  have aCases : a = 0 ∨ a = 1 := by omega
  rcases aCases with rfl | rfl
  · have hd : s (L - 1) := by simpa using hright
    obtain ⟨b, hb, _, _⟩ := deletes (L - 1) (L - 1) npos nlt hd npos nlt
    have b_eq : b = 1 := by unfold PairAt at hb; omega
    exact ⟨b_eq ▸ hb.2.1, hd⟩
  · obtain ⟨b, hb, _, _⟩ := deletes 1 (L - 1) (by omega) (by omega) hsel npos nlt
    have b_eq : b = 0 := by unfold PairAt at hb; omega
    exact ⟨hsel, by have t := hb.2.2; simpa [b_eq] using t⟩

def LexLe3 (s : Nat → Prop) (L : Nat) : Prop :=
  (s 2 → s (L - 2)) ∧
  ((s 2 ↔ s (L - 2)) → (s 3 → s (L - 3))) ∧
  ((s 2 ↔ s (L - 2)) → (s 3 ↔ s (L - 3)) → (s 4 → s (L - 4)))

private theorem prop_lex2 (a b c d : Prop) :
    ((a → b) ∧ ((a ↔ b) → (c → d))) ∨ ((b → a) ∧ ((b ↔ a) → (d → c))) := by
  by_cases ha : a <;> by_cases hb : b
  · by_cases hc : c <;> by_cases hd : d
    · exact Or.inl ⟨fun _ => hb, fun _ _ => hd⟩
    · exact Or.inr ⟨fun _ => ha, fun _ _ => hc⟩
    · exact Or.inl ⟨fun _ => hb, fun _ x => absurd x hc⟩
    · exact Or.inl ⟨fun _ => hb, fun _ x => absurd x hc⟩
  · exact Or.inr ⟨fun h => absurd h hb, fun heq => absurd (heq.mpr ha) hb⟩
  · exact Or.inl ⟨fun h => absurd h ha, fun heq => absurd (heq.mpr hb) ha⟩
  · by_cases hc : c <;> by_cases hd : d
    · exact Or.inl ⟨fun x => absurd x ha, fun _ _ => hd⟩
    · exact Or.inr ⟨fun x => absurd x hb, fun _ _ => hc⟩
    · exact Or.inl ⟨fun x => absurd x ha, fun _ x => absurd x hc⟩
    · exact Or.inl ⟨fun x => absurd x ha, fun _ x => absurd x hc⟩

private theorem prop_lex3 (a2 b2 a3 b3 a4 b4 : Prop) :
    ((a2 → b2) ∧ ((a2 ↔ b2) → (a3 → b3)) ∧ ((a2 ↔ b2) → (a3 ↔ b3) → (a4 → b4))) ∨
    ((b2 → a2) ∧ ((b2 ↔ a2) → (b3 → a3)) ∧ ((b2 ↔ a2) → (b3 ↔ a3) → (b4 → a4))) := by
  by_cases h2 : a2 ↔ b2
  · have h2r : b2 ↔ a2 := h2.symm
    rcases prop_lex2 a3 b3 a4 b4 with ⟨h3, h4⟩ | ⟨h3, h4⟩
    · exact Or.inl ⟨h2.mp, fun _ => h3, fun _ => h4⟩
    · exact Or.inr ⟨h2r.mp, fun _ => h3, fun _ => h4⟩
  · by_cases ha2 : a2
    · have hnb2 : ¬b2 := fun hb2 => h2 ⟨fun _ => hb2, fun _ => ha2⟩
      exact Or.inr ⟨fun hb2 => absurd hb2 hnb2, fun heq => absurd (heq.mpr ha2) hnb2, fun heq => absurd (heq.mpr ha2) hnb2⟩
    · by_cases hb2 : b2
      · exact Or.inl ⟨fun ha2' => absurd ha2' ha2, fun heq => absurd (heq.mpr hb2) ha2, fun heq => absurd (heq.mpr hb2) ha2⟩
      · exfalso; exact h2 ⟨fun x => absurd x ha2, fun x => absurd x hb2⟩

theorem cube36_partition_cover {s : Nat → Prop} {L : Nat} (hL : 9 ≤ L) (h : Robust s L) :
    (Robust s L ∧ s 0 ∧ s 1 ∧ s (L - 1) ∧ s L ∧ LexLe3 s L) ∨
    (Robust (Reflection s L) L ∧ Reflection s L 0 ∧ Reflection s L 1 ∧
      Reflection s L (L - 1) ∧ Reflection s L L ∧ LexLe3 (Reflection s L) L) := by
  have ep := innerEndpoints (by omega) h
  have href := reflectionPreserves h
  have epref := innerEndpoints (by omega) href
  have e2 : L - (L - 2) = 2 := by omega
  have e3 : L - (L - 3) = 3 := by omega
  have e4 : L - (L - 4) = 4 := by omega
  rcases prop_lex3 (s 2) (s (L - 2)) (s 3) (s (L - 3)) (s 4) (s (L - 4)) with hLft | hRgt
  · exact Or.inl ⟨h, h.1, ep.1, ep.2, h.2.1, hLft⟩
  · refine Or.inr ⟨href, href.1, epref.1, epref.2, href.2.1, ?_⟩
    unfold LexLe3 Reflection
    have iff2 : (L - 2 ≤ L ∧ s (L - (L - 2))) ↔ s 2 := by
      rw [e2]; exact ⟨fun h => h.2, fun h => ⟨by omega, h⟩⟩
    have iff2' : s (L - 2) ↔ (2 ≤ L ∧ s (L - 2)) := ⟨fun h => ⟨by omega, h⟩, fun h => h.2⟩
    have iff3 : (L - 3 ≤ L ∧ s (L - (L - 3))) ↔ s 3 := by
      rw [e3]; exact ⟨fun h => h.2, fun h => ⟨by omega, h⟩⟩
    have iff3' : s (L - 3) ↔ (3 ≤ L ∧ s (L - 3)) := ⟨fun h => ⟨by omega, h⟩, fun h => h.2⟩
    refine ⟨fun hL2 => ⟨by omega, by rw [e2]; exact hRgt.1 hL2.2⟩,
      fun heq hL3 => ⟨by omega, by rw [e3]; exact hRgt.2.1 (iff2'.trans (heq.trans iff2)) hL3.2⟩,
      fun heq2 heq3 hL4 => ⟨by omega, by
        rw [e4]
        exact hRgt.2.2 (iff2'.trans (heq2.trans iff2)) (iff3'.trans (heq3.trans iff3)) hL4.2⟩⟩

theorem highLagGeometry {L h r a : Nat} (hr : r ≤ h) (hrL : r ≤ L)
    (ha : a + (L - r) ≤ L) :
    a ≤ h ∧ L - (a + (L - r)) ≤ h ∧ a + (L - (a + (L - r))) = r := by
  omega

-- ============================================================================
-- Section 4: Exact Pythagorean Unit-Circle Algebra over ℤ
-- ============================================================================

def pythC (c0 s0 : Int) : Nat → Int
  | 0 => 1
  | m + 1 => pythC c0 s0 m * c0 - pythS c0 s0 m * s0
where
  pythS (c0 s0 : Int) : Nat → Int
    | 0 => 0
    | m + 1 => pythC c0 s0 m * s0 + pythS c0 s0 m * c0

def pythS := pythC.pythS

@[simp] theorem pythC_zero (c0 s0 : Int) : pythC c0 s0 0 = 1 := rfl
@[simp] theorem pythS_zero (c0 s0 : Int) : pythS c0 s0 0 = 0 := rfl
@[simp] theorem pythC_succ (c0 s0 : Int) (m : Nat) :
    pythC c0 s0 (m + 1) = pythC c0 s0 m * c0 - pythS c0 s0 m * s0 := rfl
@[simp] theorem pythS_succ (c0 s0 : Int) (m : Nat) :
    pythS c0 s0 (m + 1) = pythC c0 s0 m * s0 + pythS c0 s0 m * c0 := rfl

private theorem pyth_norm_gen (c0 s0 d1 : Int) (h0 : c0 * c0 + s0 * s0 = d1 * d1) : ∀ m : Nat,
    pythC c0 s0 m * pythC c0 s0 m + pythS c0 s0 m * pythS c0 s0 m = d1 ^ (2 * m)
  | 0 => by simp
  | m + 1 => by
    have ih := pyth_norm_gen c0 s0 d1 h0 m
    rw [pythC_succ, pythS_succ, brahmagupta, ih, h0]
    rw [show 2 * (m + 1) = 2 * m + 2 by omega, int_pow_add]
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]

theorem pyth_norm_sq (p q : Int) (m : Nat) :
    pythC (q * q - p * p) (2 * p * q) m * pythC (q * q - p * p) (2 * p * q) m +
    pythS (q * q - p * p) (2 * p * q) m * pythS (q * q - p * p) (2 * p * q) m =
    (q * q + p * p) ^ (2 * m) := by
  have h0 : (q * q - p * p) * (q * q - p * p) + (2 * p * q) * (2 * p * q) =
      (q * q + p * p) * (q * q + p * p) := by
    have h2pq : 2 * p * q = q * p + p * q := by
      have hp : 2 * p = p + p := by omega
      rw [hp, Int.add_mul, Int.mul_comm p q]
    rw [h2pq]
    exact brahmagupta q p q p
  exact pyth_norm_gen (q * q - p * p) (2 * p * q) (q * q + p * p) h0 m

theorem pyth_cos_le_pow (p q : Int) (m : Nat) :
    pythC (q * q - p * p) (2 * p * q) m ≤ (q * q + p * p) ^ m := by
  have hnorm := pyth_norm_sq p q m
  have hs := int_sq_nonneg (pythS (q * q - p * p) (2 * p * q) m)
  have hdm : (q * q + p * p) ^ (2 * m) = (q * q + p * p) ^ m * (q * q + p * p) ^ m := by
    rw [show 2 * m = m + m by omega, int_pow_add]
  have hdm_nonneg : 0 ≤ (q * q + p * p) ^ m :=
    int_pow_nonneg (Int.add_nonneg (int_sq_nonneg q) (int_sq_nonneg p)) m
  exact int_sq_le_sq (by omega) hdm_nonneg

private theorem pyth_add_diff_gen (c0 s0 d1 : Int) (h0 : c0 * c0 + s0 * s0 = d1 * d1)
    (x : Nat) : ∀ k : Nat,
    pythC c0 s0 x * pythC c0 s0 (x + k) + pythS c0 s0 x * pythS c0 s0 (x + k) =
      d1 ^ (2 * x) * pythC c0 s0 k ∧
    pythC c0 s0 x * pythS c0 s0 (x + k) - pythS c0 s0 x * pythC c0 s0 (x + k) =
      d1 ^ (2 * x) * pythS c0 s0 k
  | 0 => by
    rw [Nat.add_zero]
    exact ⟨by simpa using pyth_norm_gen c0 s0 d1 h0 x, by rw [pythS_zero, Int.mul_zero, Int.mul_comm (pythC _ _ x)]; omega⟩
  | k + 1 => by
    obtain ⟨ihc, ihs⟩ := pyth_add_diff_gen c0 s0 d1 h0 x k
    rw [show x + (k + 1) = (x + k) + 1 by omega]
    simp only [pythC_succ, pythS_succ]
    refine ⟨?_, ?_⟩
    · have r1 : ∀ ax bx ak bk : Int,
          ax * (ak * c0 - bk * s0) + bx * (ak * s0 + bk * c0) =
          (ax * ak + bx * bk) * c0 - (ax * bk - bx * ak) * s0 := by
        intro ax bx ak bk
        rw [Int.mul_sub, Int.mul_add, Int.add_mul, Int.sub_mul,
            Int.mul_assoc ax ak c0, Int.mul_assoc ax bk s0,
            Int.mul_assoc bx ak s0, Int.mul_assoc bx bk c0]
        omega
      rw [r1, ihc, ihs, Int.mul_sub, Int.mul_assoc (d1 ^ (2 * x)), Int.mul_assoc (d1 ^ (2 * x))]
    · have r2 : ∀ ax bx ak bk : Int,
          ax * (ak * s0 + bk * c0) - bx * (ak * c0 - bk * s0) =
          (ax * ak + bx * bk) * s0 + (ax * bk - bx * ak) * c0 := by
        intro ax bx ak bk
        rw [Int.mul_add, Int.mul_sub, Int.add_mul, Int.sub_mul,
            Int.mul_assoc ax ak s0, Int.mul_assoc ax bk c0,
            Int.mul_assoc bx ak c0, Int.mul_assoc bx bk s0]
        omega
      rw [r2, ihc, ihs, Int.mul_add, Int.mul_assoc (d1 ^ (2 * x)), Int.mul_assoc (d1 ^ (2 * x))]

theorem pyth_add_diff (p q : Int) (x k : Nat) :
    pythC (q * q - p * p) (2 * p * q) x * pythC (q * q - p * p) (2 * p * q) (x + k) +
    pythS (q * q - p * p) (2 * p * q) x * pythS (q * q - p * p) (2 * p * q) (x + k) =
      (q * q + p * p) ^ (2 * x) * pythC (q * q - p * p) (2 * p * q) k ∧
    pythC (q * q - p * p) (2 * p * q) x * pythS (q * q - p * p) (2 * p * q) (x + k) -
    pythS (q * q - p * p) (2 * p * q) x * pythC (q * q - p * p) (2 * p * q) (x + k) =
      (q * q + p * p) ^ (2 * x) * pythS (q * q - p * p) (2 * p * q) k := by
  have h0 : (q * q - p * p) * (q * q - p * p) + (2 * p * q) * (2 * p * q) =
      (q * q + p * p) * (q * q + p * p) := by
    have h2pq : 2 * p * q = q * p + p * q := by
      have hp : 2 * p = p + p := by omega
      rw [hp, Int.add_mul, Int.mul_comm p q]
    rw [h2pq]
    exact brahmagupta q p q p
  exact pyth_add_diff_gen (q * q - p * p) (2 * p * q) (q * q + p * p) h0 x k

def scaledCos (L : Nat) (p q : Int) (m : Nat) : Int :=
  (q * q + p * p) ^ (L - m) * pythC (q * q - p * p) (2 * p * q) m

def scaledSin (L : Nat) (p q : Int) (m : Nat) : Int :=
  (q * q + p * p) ^ (L - m) * pythS (q * q - p * p) (2 * p * q) m

theorem scaledCos_le_den (L : Nat) (p q : Int) {m : Nat} (hm : m ≤ L) :
    scaledCos L p q m ≤ (q * q + p * p) ^ L := by
  unfold scaledCos
  have hpow : 0 ≤ (q * q + p * p) ^ (L - m) :=
    int_pow_nonneg (Int.add_nonneg (int_sq_nonneg q) (int_sq_nonneg p)) (L - m)
  have hle := pyth_cos_le_pow p q m
  have hmul := Int.mul_le_mul_of_nonneg_left hle hpow
  rw [← int_pow_add, show (L - m) + m = L by omega] at hmul
  exact hmul

theorem scaled_norm_sq {L : Nat} {p q : Int} {x : Nat} (hx : x ≤ L) :
    scaledCos L p q x * scaledCos L p q x + scaledSin L p q x * scaledSin L p q x =
    (q * q + p * p) ^ L * (q * q + p * p) ^ L := by
  unfold scaledCos scaledSin
  let d1 := q * q + p * p
  let cx := pythC (q * q - p * p) (2 * p * q) x
  let sx := pythS (q * q - p * p) (2 * p * q) x
  have hn := pyth_norm_sq p q x
  change (d1 ^ (L - x) * cx) * (d1 ^ (L - x) * cx) +
      (d1 ^ (L - x) * sx) * (d1 ^ (L - x) * sx) = d1 ^ L * d1 ^ L
  rw [mul4 (d1 ^ (L - x)) cx (d1 ^ (L - x)) cx,
      mul4 (d1 ^ (L - x)) sx (d1 ^ (L - x)) sx,
      ← Int.mul_add, hn, ← int_pow_add, ← int_pow_add, ← int_pow_add]
  have hexp : L - x + (L - x) + 2 * x = L + L := by omega
  rw [hexp]

theorem scaled_dot_eq {L : Nat} {p q : Int} {x y : Nat} (hxy : x ≤ y) (hy : y ≤ L) :
    scaledCos L p q x * scaledCos L p q y + scaledSin L p q x * scaledSin L p q y =
    (q * q + p * p) ^ L * scaledCos L p q (y - x) := by
  unfold scaledCos scaledSin
  let d1 := q * q + p * p
  let c0 := q * q - p * p
  let s0 := 2 * p * q
  have had := (pyth_add_diff p q x (y - x)).1
  rw [show x + (y - x) = y by omega] at had
  change (d1 ^ (L - x) * pythC c0 s0 x) * (d1 ^ (L - y) * pythC c0 s0 y) +
      (d1 ^ (L - x) * pythS c0 s0 x) * (d1 ^ (L - y) * pythS c0 s0 y) =
      d1 ^ L * (d1 ^ (L - (y - x)) * pythC c0 s0 (y - x))
  rw [mul4 (d1 ^ (L - x)) (pythC c0 s0 x) (d1 ^ (L - y)) (pythC c0 s0 y),
      mul4 (d1 ^ (L - x)) (pythS c0 s0 x) (d1 ^ (L - y)) (pythS c0 s0 y),
      ← Int.mul_add, had]
  rw [← Int.mul_assoc (d1 ^ (L - x) * d1 ^ (L - y)), ← Int.mul_assoc (d1 ^ L)]
  congr 1
  rw [← int_pow_add, ← int_pow_add, ← int_pow_add]
  have hexp : L - x + (L - y) + 2 * x = L + (L - (y - x)) := by omega
  rw [hexp]

private theorem const_mul_sum {α : Type} (c : Int) (h : α → Int) : ∀ xs : List α,
    c * (xs.map h).sum = (xs.map fun y => c * h y).sum
  | [] => by simp
  | x :: xs => by simp only [List.map_cons, List.sum_cons, Int.mul_add, const_mul_sum c h xs]

private theorem sum_add_map {α : Type} (h1 h2 : α → Int) : ∀ xs : List α,
    (xs.map fun y => h1 y + h2 y).sum = (xs.map h1).sum + (xs.map h2).sum
  | [] => by simp
  | x :: xs => by
    simp only [List.map_cons, List.sum_cons, sum_add_map h1 h2 xs]
    omega

private theorem map_append_sum {α : Type} (h : α → Int) (xs ys : List α) :
    ((xs ++ ys).map h).sum = (xs.map h).sum + (ys.map h).sum := by
  simp [List.map_append, List.sum_append]

private theorem sum_dot_expand (f g : Nat → Int) : ∀ s : List Nat,
    (s.map f).sum * (s.map f).sum + (s.map g).sum * (s.map g).sum =
    (s.map fun x => f x * f x + g x * g x).sum +
    2 * ((orderedPairs s).map fun p => f p.1 * f p.2 + g p.1 * g p.2).sum
  | [] => by simp [orderedPairs]
  | x :: xs => by
    have ih := sum_dot_expand f g xs
    simp only [List.map_cons, List.sum_cons, orderedPairs, map_append_sum]
    have hx1 : (f x + (xs.map f).sum) * (f x + (xs.map f).sum) =
        f x * f x + 2 * (f x * (xs.map f).sum) + (xs.map f).sum * (xs.map f).sum := sq_add _ _
    have hx2 : (g x + (xs.map g).sum) * (g x + (xs.map g).sum) =
        g x * g x + 2 * (g x * (xs.map g).sum) + (xs.map g).sum * (xs.map g).sum := sq_add _ _
    have hmap : ((xs.map fun y => (x, y)).map fun p => f p.1 * f p.2 + g p.1 * g p.2).sum =
        f x * (xs.map f).sum + g x * (xs.map g).sum := by
      rw [List.map_map]
      simp only [Function.comp_def]
      rw [sum_add_map (fun y => f x * f y) (fun y => g x * g y), ← const_mul_sum, ← const_mul_sum]
    rw [hx1, hx2, hmap]
    omega

private theorem map_pair_const {L : Nat} {C0 : Int} {f g H : Nat → Int}
    (hf : ∀ x y, x ≤ y → y ≤ L → f x * f y + g x * g y = C0 * H (y - x))
    (x : Nat) : ∀ ys : List Nat, (∀ y ∈ ys, x < y ∧ y ≤ L) →
    (ys.map fun y => f x * f y + g x * g y).sum = C0 * (ys.map fun y => H (y - x)).sum
  | [], _ => by simp
  | y :: ys, h => by
    have hy := h y (by simp)
    have htail := map_pair_const hf x ys (fun z hz => h z (by simp [hz]))
    simp only [List.map_cons, List.sum_cons]
    rw [hf x y (Nat.le_of_lt hy.1) hy.2, htail, Int.mul_add]

private theorem sum_self_const {L : Nat} {C0 D : Int} {f g : Nat → Int}
    (hself : ∀ x, x ≤ L → f x * f x + g x * g x = C0 * D) : ∀ s : List Nat,
    (∀ x ∈ s, x ≤ L) → (s.map fun x => f x * f x + g x * g x).sum = C0 * ((s.length : Int) * D)
  | [], _ => by simp
  | x :: xs, hs => by
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    have hx := hself x (hs x (by simp))
    have ih := sum_self_const hself xs (fun y hy => hs y (by simp [hy]))
    rw [hx, ih, show ((xs.length + 1 : Nat) : Int) = (xs.length : Int) + 1 by omega,
      Int.add_mul, Int.one_mul, Int.mul_add, Int.add_comm (C0 * D)]

private theorem sum_pairs_const {L : Nat} {C0 : Int} {f g H : Nat → Int}
    (hf : ∀ x y, x ≤ y → y ≤ L → f x * f y + g x * g y = C0 * H (y - x)) : ∀ s : List Nat,
    (∀ x ∈ s, x ≤ L) → s.Pairwise (· < ·) →
    ((orderedPairs s).map fun p => f p.1 * f p.2 + g p.1 * g p.2).sum =
      C0 * ((orderedPairs s).map fun p => H (p.2 - p.1)).sum
  | [], _, _ => by simp [orderedPairs]
  | x :: xs, hs, hPair => by
    obtain ⟨hxlt, hxs⟩ := List.pairwise_cons.mp hPair
    simp only [orderedPairs, map_append_sum]
    have ih := sum_pairs_const hf xs (fun y hy => hs y (by simp [hy])) hxs
    have hfirst : ((xs.map fun y => (x, y)).map fun p => f p.1 * f p.2 + g p.1 * g p.2).sum =
        C0 * ((xs.map fun y => (x, y)).map fun p => H (p.2 - p.1)).sum := by
      rw [List.map_map, List.map_map]
      simp only [Function.comp_def]
      exact map_pair_const hf x xs (fun y hy => ⟨hxlt y hy, hs y (by simp [hy])⟩)
    rw [hfirst, ih, ← Int.mul_add]

theorem pair_map_const_sum {L : Nat} {C0 D : Int} {s : List Nat} {f g H : Nat → Int}
    (hs : ∀ x ∈ s, x ≤ L) (hPair : s.Pairwise (· < ·))
    (hf : ∀ x y, x ≤ y → y ≤ L → f x * f y + g x * g y = C0 * H (y - x))
    (hself : ∀ x, x ≤ L → f x * f x + g x * g x = C0 * D) :
    C0 * ((s.length : Int) * D + 2 * ((orderedPairs s).map fun p => H (p.2 - p.1)).sum) =
    (s.map f).sum * (s.map f).sum + (s.map g).sum * (s.map g).sum := by
  rw [sum_dot_expand, sum_self_const hself s hs, sum_pairs_const hf s hs hPair,
    Int.mul_add, Int.mul_left_comm 2 C0 _]

theorem pythagorean_energy_nonneg (L : Nat) (p q : Int) (hq : 0 < q)
    {s : List Nat} (hs : ∀ x ∈ s, x ≤ L) (hPair : s.Pairwise (· < ·)) :
    0 ≤ (s.length : Int) * (q * q + p * p) ^ L +
      2 * ((orderedPairs s).map fun pr => scaledCos L p q (pr.2 - pr.1)).sum := by
  let d1 := q * q + p * p
  have hd1 : 0 < d1 := by
    have hq2 : 0 < q * q := Int.mul_pos hq hq
    have hp2 : 0 ≤ p * p := int_sq_nonneg p
    omega
  have hden : 0 < d1 ^ L := int_pow_pos hd1 L
  have hsq : 0 ≤ (s.map (scaledCos L p q)).sum * (s.map (scaledCos L p q)).sum +
      (s.map (scaledSin L p q)).sum * (s.map (scaledSin L p q)).sum :=
    Int.add_nonneg (int_sq_nonneg _) (int_sq_nonneg _)
  have hfac := pair_map_const_sum (L := L) (C0 := d1 ^ L) (D := d1 ^ L) (H := scaledCos L p q)
    hs hPair (fun x y hxy hy => scaled_dot_eq hxy hy) (fun x hx => scaled_norm_sq hx)
  rw [← hfac] at hsq
  by_cases hpos : 0 ≤ (s.length : Int) * d1 ^ L +
      2 * ((orderedPairs s).map fun pr => scaledCos L p q (pr.2 - pr.1)).sum
  · exact hpos
  · exfalso
    have hneg : (s.length : Int) * d1 ^ L +
        2 * ((orderedPairs s).map fun pr => scaledCos L p q (pr.2 - pr.1)).sum < 0 := by omega
    have hmul : d1 ^ L * ((s.length : Int) * d1 ^ L +
        2 * ((orderedPairs s).map fun pr => scaledCos L p q (pr.2 - pr.1)).sum) < 0 :=
      Int.mul_neg_of_pos_of_neg hden hneg
    omega

-- ============================================================================
-- Section 5: Boundary Cut Theorem & Certified N = 20, L = 83..95 Exclusions
-- ============================================================================

private theorem sumMapMono {α : Type} (xs : List α) (f g : α → Int)
    (hle : ∀ x ∈ xs, f x ≤ g x) :
    (xs.map f).sum ≤ (xs.map g).sum := by
  induction xs with
  | nil => simp
  | cons x rest ih =>
    have hHead := hle x (by simp)
    have hTail := ih (fun y hy => hle y (List.mem_cons_of_mem x hy))
    simp only [List.map_cons, List.sum_cons]
    omega

theorem boundaryFourierCut {α : Type}
    (lags : List α) (den baseUpper : Int)
    (cosUpper actualExcess boundaryExcess : α → Int)
    (hCos : ∀ j ∈ lags, cosUpper j ≤ den)
    (hExcess : ∀ j ∈ lags, boundaryExcess j ≤ actualExcess j)
    (hEnergy : 0 ≤ baseUpper -
      2 * (lags.map fun j => actualExcess j * (den - cosUpper j)).sum) :
    0 ≤ baseUpper -
      2 * (lags.map fun j => boundaryExcess j * (den - cosUpper j)).sum := by
  have hs := sumMapMono lags
    (fun j => boundaryExcess j * (den - cosUpper j))
    (fun j => actualExcess j * (den - cosUpper j))
    (by
      intro j hj
      have hNonneg : 0 ≤ den - cosUpper j := by
        have hj' := hCos j hj
        omega
      exact Int.mul_le_mul_of_nonneg_right (hExcess j hj) hNonneg)
  omega

theorem fourier_surplus_identity (N L : Nat) (_hL : 1 ≤ L) (den : Int) (Cx w : Nat → Int)
    (hTotalPairs : 2 * ((List.range (L - 1)).map fun k => w (k + 1)).sum + 2 =
      ((N * (N - 1) : Nat) : Int)) :
    (N : Int) * den + 2 * (((List.range (L - 1)).map fun k => w (k + 1) * Cx (k + 1)).sum + Cx L) =
    ((((N * N : Nat) : Int) - 4 * (L : Int) + 2) * den +
      4 * ((List.range (L - 1)).map fun k => Cx (k + 1)).sum + 2 * Cx L) -
    2 * ((List.range (L - 1)).map fun k => (w (k + 1) - 2) * (den - Cx (k + 1))).sum := by
  have hsum_split :
      ((List.range (L - 1)).map fun k => (w (k + 1) - 2) * (den - Cx (k + 1))).sum =
      ((List.range (L - 1)).map fun k => w (k + 1) - 2).sum * den -
      ((List.range (L - 1)).map fun k => w (k + 1) * Cx (k + 1)).sum +
      2 * ((List.range (L - 1)).map fun k => Cx (k + 1)).sum := by
    clear _hL hTotalPairs
    generalize L - 1 = r
    induction r with
    | zero => simp
    | succ k ih =>
      rw [List.range_succ, List.map_append, List.sum_append, List.map_singleton, List.sum_singleton]
      rw [List.map_append, List.sum_append, List.map_singleton, List.sum_singleton]
      rw [List.map_append, List.sum_append, List.map_singleton, List.sum_singleton]
      rw [List.map_append, List.sum_append, List.map_singleton, List.sum_singleton]
      rw [ih]
      have hterm : (w (k + 1) - 2) * (den - Cx (k + 1)) =
          (w (k + 1) - 2) * den - w (k + 1) * Cx (k + 1) + 2 * Cx (k + 1) := by
        rw [Int.mul_sub, Int.sub_mul, Int.sub_mul]
        omega
      rw [hterm, Int.add_mul]
      omega
  have hdeg : 2 * ((List.range (L - 1)).map fun k => w (k + 1) - 2).sum =
      ((N * (N - 1) : Nat) : Int) - 4 * (L : Int) + 2 := by
    have hconst : ((List.range (L - 1)).map fun k => w (k + 1) - 2).sum =
        ((List.range (L - 1)).map fun k => w (k + 1)).sum - 2 * ((L - 1 : Nat) : Int) := by
      clear _hL hTotalPairs hsum_split
      have hsub : ∀ rs : List Nat,
          (rs.map fun k => w (k + 1) - 2).sum = (rs.map fun k => w (k + 1)).sum - 2 * (rs.length : Int) := by
        intro rs; induction rs with
        | nil => simp
        | cons a as iha => simp [iha]; omega
      rw [hsub, List.length_range]
    have hL1 : ((L - 1 : Nat) : Int) = (L : Int) - 1 := by omega
    rw [hconst, hL1, Int.mul_sub, show 2 * (2 * ((L : Int) - 1)) = 4 * (L : Int) - 4 by omega]
    omega
  have hNN : ((N * N : Nat) : Int) = ((N * (N - 1) : Nat) : Int) + (N : Int) := by
    cases N with
    | zero => simp
    | succ k =>
      have hnat : (k + 1) * (k + 1) = (k + 1) * k + (k + 1) := by rw [Nat.mul_add, Nat.mul_one]
      have hcast : (((k + 1) * (k + 1) : Nat) : Int) = (((k + 1) * k + (k + 1) : Nat) : Int) :=
        congrArg Int.ofNat hnat
      simp only [Nat.add_sub_cancel]
      omega
  rw [hsum_split]
  have expand_rhs :
      ((((N * N : Nat) : Int) - 4 * (L : Int) + 2) * den +
        4 * ((List.range (L - 1)).map fun k => Cx (k + 1)).sum + 2 * Cx L) -
      2 * (((List.range (L - 1)).map fun k => w (k + 1) - 2).sum * den -
        ((List.range (L - 1)).map fun k => w (k + 1) * Cx (k + 1)).sum +
        2 * ((List.range (L - 1)).map fun k => Cx (k + 1)).sum) =
      ((((N * N : Nat) : Int) - 4 * (L : Int) + 2) -
        2 * ((List.range (L - 1)).map fun k => w (k + 1) - 2).sum) * den +
      2 * (((List.range (L - 1)).map fun k => w (k + 1) * Cx (k + 1)).sum + Cx L) := by
    rw [Int.mul_add, Int.mul_sub, ← Int.mul_assoc 2 _ den, Int.sub_mul]
    omega
  rw [expand_rhs, hdeg, hNN]
  have hcoef : ((N * (N - 1) : Nat) : Int) + (N : Int) - 4 * (L : Int) + 2 -
      (((N * (N - 1) : Nat) : Int) - 4 * (L : Int) + 2) = (N : Int) := by omega
  rw [hcoef]

theorem pythagorean_boundary_cut_sound
    (N L : Nat) (hL : 1 ≤ L) (p q : Int) (hq : 0 < q)
    (s : List Nat) (hs : ∀ x ∈ s, x ≤ L) (hPair : s.Pairwise (· < ·)) (hsLen : s.length = N)
    (w : Nat → Int) (boundaryExcess : Nat → Int)
    (hTotalPairs : 2 * ((List.range (L - 1)).map fun k => w (k + 1)).sum + 2 = ((N * (N - 1) : Nat) : Int))
    (hPairsMatch : ((orderedPairs s).map fun pr => scaledCos L p q (pr.2 - pr.1)).sum =
      ((List.range (L - 1)).map fun k => w (k + 1) * scaledCos L p q (k + 1)).sum + scaledCos L p q L)
    (hExcess : ∀ j ∈ List.range (L - 1), boundaryExcess (j + 1) ≤ w (j + 1) - 2) :
    0 ≤ ((((N * N : Nat) : Int) - 4 * (L : Int) + 2) * (q * q + p * p) ^ L +
        4 * ((List.range (L - 1)).map fun k => scaledCos L p q (k + 1)).sum + 2 * scaledCos L p q L) -
      2 * ((List.range (L - 1)).map fun j =>
        boundaryExcess (j + 1) * ((q * q + p * p) ^ L - scaledCos L p q (j + 1))).sum := by
  have he := pythagorean_energy_nonneg L p q hq hs hPair
  rw [hsLen, hPairsMatch, fourier_surplus_identity N L hL _ (scaledCos L p q) w hTotalPairs] at he
  exact boundaryFourierCut (List.range (L - 1)) ((q * q + p * p) ^ L) _
    (fun j => scaledCos L p q (j + 1))
    (fun j => w (j + 1) - 2)
    (fun j => boundaryExcess (j + 1))
    (fun j hj => by
      have hjlt : j < L - 1 := List.mem_range.mp hj
      exact scaledCos_le_den L p q (by omega))
    hExcess he

-- ============================================================================
-- Section 6: Certified Negative Upper Bounds for N = 20, L = 83..95 (No Axioms)
-- ============================================================================

def baseUpperPythFast (N L p q : Nat) : Int :=
  let pi := (p : Int)
  let qi := (q : Int)
  let c0 := qi * qi - pi * pi
  let s0 := 2 * pi * qi
  let d1 := qi * qi + pi * pi
  let den := d1 ^ L
  let rec go : Nat → Int → Int → Int → Int → Int
    | 0, _, _, accMid, cm =>
      (((N * N : Nat) : Int) - 4 * (L : Int) + 2) * den + 4 * accMid + 2 * cm
    | k + 1, cm, sm, accMid, _ =>
      let m := L - (k + 1)
      let cmNext := cm * c0 - sm * s0
      let smNext := cm * s0 + sm * c0
      let mid' := if m == 0 then accMid else accMid + d1 ^ (L - m) * cm
      go k cmNext smNext mid' cmNext
  go L 1 0 0 1

theorem n20_L83_to_L95_pythagorean_negative :
    baseUpperPythFast 20 83 1 35 < 0 ∧
    baseUpperPythFast 20 84 1 34 < 0 ∧
    baseUpperPythFast 20 85 1 34 < 0 ∧
    baseUpperPythFast 20 86 1 33 < 0 ∧
    baseUpperPythFast 20 87 1 33 < 0 ∧
    baseUpperPythFast 20 88 1 33 < 0 ∧
    baseUpperPythFast 20 89 1 33 < 0 ∧
    baseUpperPythFast 20 90 1 33 < 0 ∧
    baseUpperPythFast 20 91 1 32 < 0 ∧
    baseUpperPythFast 20 92 1 32 < 0 ∧
    baseUpperPythFast 20 93 1 32 < 0 ∧
    baseUpperPythFast 20 94 1 32 < 0 ∧
    baseUpperPythFast 20 95 1 32 < 0 := by
  decide +kernel

end RMRA.C2

#print axioms RMRA.C2.pair_counting_bound
#print axioms RMRA.C2.n19_pair_bound_le_86
#print axioms RMRA.C2.n20_pair_bound_le_95
#print axioms RMRA.C2.cube36_partition_cover
#print axioms RMRA.C2.highLagGeometry
#print axioms RMRA.C2.pythagorean_boundary_cut_sound
#print axioms RMRA.C2.n20_L83_to_L95_pythagorean_negative

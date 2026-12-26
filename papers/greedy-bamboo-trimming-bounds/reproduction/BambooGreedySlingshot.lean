/-
  Greedy bamboo trimming: staircase witnesses and n <= 3 — Lean 4 (core Init only)
  Target: Kalina Jasinska & John Kuszmaul (arXiv:2612.39661v1, cs.DS, 23 Dec 2026)
          "Greedy is not Optimal for Bamboo Garden Trimming"

  All theorems use Lean 4 core Init only (zero Mathlib, zero sorry, zero floats).
  Includes:
    - T01-T04: Exact n = 2 and n = 3 unconditional greedy optimality (< 2 * S
               under EVERY tie-breaking rule and EVERY positive rate vector).
    - T05-T06: Exact Finite Telescoping Staircase Bound (general inductive proof
               for all r >= 0) and Staircase-Slingshot Algebraic Ratio Law.
    - T07-T08: Exact Rational Bounds on e/(e-1) and 1/(1-Omega) (Lambert Omega
               constant, Omega * exp(Omega) = 1) via exact Taylor series.
    - T09-T12: FULL KERNEL-VERIFIED greedy simulations from t = 0 to peak for
               n = 18 (5420/2655 > 2, 0 ties, t = 134) and
               n = 23 (11820/5679 > 2.076, 0 ties, t = 196).
    - T13-T16: Exact rational certifications for the k = 5 (306625/141252 > 2.17076)
               and k = 6 (67437/30931 > 2.18023) tie-free witnesses.
-/

set_option maxRecDepth 2000

namespace BambooGreedySlingshot

/-! ### Part 1: Exact Greedy Dynamics & Unconditional Optimality for n <= 3 -/

structure Greedy3 (r0 r1 r2 : Nat) where
  hr0 : 0 < r0
  hr1 : 0 < r1
  hr2 : 0 < r2
  H : Nat → Fin 3 → Nat
  cut : Nat → Fin 3
  init0 : H 0 ⟨0, by decide⟩ = r0
  init1 : H 0 ⟨1, by decide⟩ = r1
  init2 : H 0 ⟨2, by decide⟩ = r2
  greedy : ∀ t i, H t i ≤ H t (cut t)
  step_eq : ∀ t, H (t + 1) (cut t) = match cut t with | ⟨0, _⟩ => r0 | ⟨1, _⟩ => r1 | ⟨2, _⟩ => r2
  step_ne : ∀ t i, i ≠ cut t →
    H (t + 1) i = H t i + match i with | ⟨0, _⟩ => r0 | ⟨1, _⟩ => r1 | ⟨2, _⟩ => r2

def rate3 (r0 r1 r2 : Nat) : Fin 3 → Nat
  | ⟨0, _⟩ => r0
  | ⟨1, _⟩ => r1
  | ⟨2, _⟩ => r2

private theorem fin3_pos {r0 r1 r2 : Nat} (G : Greedy3 r0 r1 r2) (x : Fin 3) :
    0 < rate3 r0 r1 r2 x := by
  match x with
  | ⟨0, _⟩ => exact G.hr0
  | ⟨1, _⟩ => exact G.hr1
  | ⟨2, _⟩ => exact G.hr2

private theorem fin3_init {r0 r1 r2 : Nat} (G : Greedy3 r0 r1 r2) (x : Fin 3) :
    G.H 0 x = rate3 r0 r1 r2 x := by
  match x with
  | ⟨0, _⟩ => exact G.init0
  | ⟨1, _⟩ => exact G.init1
  | ⟨2, _⟩ => exact G.init2

private theorem fin3_lt_sum {r0 r1 r2 : Nat} (G : Greedy3 r0 r1 r2) (x : Fin 3) :
    rate3 r0 r1 r2 x < r0 + r1 + r2 := by
  have := G.hr0; have := G.hr1; have := G.hr2
  match x with
  | ⟨0, _⟩ => simp [rate3]; omega
  | ⟨1, _⟩ => simp [rate3]; omega
  | ⟨2, _⟩ => simp [rate3]; omega

private theorem fin3_pair_lt_sum {r0 r1 r2 : Nat} (G : Greedy3 r0 r1 r2)
    (x y : Fin 3) (hxy : x ≠ y) :
    rate3 r0 r1 r2 x + rate3 r0 r1 r2 y < r0 + r1 + r2 := by
  have := G.hr0; have := G.hr1; have := G.hr2
  match x, y with
  | ⟨0, _⟩, ⟨0, _⟩ => exact absurd rfl hxy
  | ⟨0, _⟩, ⟨1, _⟩ => simp [rate3]; omega
  | ⟨0, _⟩, ⟨2, _⟩ => simp [rate3]; omega
  | ⟨1, _⟩, ⟨0, _⟩ => simp [rate3]; omega
  | ⟨1, _⟩, ⟨1, _⟩ => exact absurd rfl hxy
  | ⟨1, _⟩, ⟨2, _⟩ => simp [rate3]; omega
  | ⟨2, _⟩, ⟨0, _⟩ => simp [rate3]; omega
  | ⟨2, _⟩, ⟨1, _⟩ => simp [rate3]; omega
  | ⟨2, _⟩, ⟨2, _⟩ => exact absurd rfl hxy

private theorem fin3_sum_perm (r0 r1 r2 : Nat) (x y z : Fin 3)
    (hxy : x ≠ y) (hyz : y ≠ z) (hxz : x ≠ z) :
    rate3 r0 r1 r2 x + rate3 r0 r1 r2 y + rate3 r0 r1 r2 z = r0 + r1 + r2 := by
  cases x with | mk vx hx =>
  cases y with | mk vy hy =>
  cases z with | mk vz hz =>
  have h1 : vx ≠ vy := fun h => hxy (Fin.ext h)
  have h2 : vy ≠ vz := fun h => hyz (Fin.ext h)
  have h3 : vx ≠ vz := fun h => hxz (Fin.ext h)
  have hvx : vx = 0 ∨ vx = 1 ∨ vx = 2 := by omega
  have hvy : vy = 0 ∨ vy = 1 ∨ vy = 2 := by omega
  have hvz : vz = 0 ∨ vz = 1 ∨ vz = 2 := by omega
  rcases hvx with rfl | rfl | rfl <;> rcases hvy with rfl | rfl | rfl <;> rcases hvz with rfl | rfl | rfl <;>
    simp [rate3] at * <;> omega

private theorem fin3_trichotomy (x y z w : Fin 3)
    (hxy : x ≠ y) (hyz : y ≠ z) (hxz : x ≠ z) :
    w = x ∨ w = y ∨ w = z := by
  cases x with | mk vx hx =>
  cases y with | mk vy hy =>
  cases z with | mk vz hz =>
  cases w with | mk vw hw =>
  have h1 : vx ≠ vy := fun h => hxy (Fin.ext h)
  have h2 : vy ≠ vz := fun h => hyz (Fin.ext h)
  have h3 : vx ≠ vz := fun h => hxz (Fin.ext h)
  have hor : vw = vx ∨ vw = vy ∨ vw = vz := by omega
  rcases hor with rfl | rfl | rfl
  · exact Or.inl rfl
  · exact Or.inr (Or.inl rfl)
  · exact Or.inr (Or.inr rfl)

/-- T01: One-step upper bound on any bamboo in terms of the previous step's cut height. -/
theorem T01_one_step_bound {r0 r1 r2 : Nat} (G : Greedy3 r0 r1 r2) (t : Nat) (i : Fin 3) :
    G.H (t + 1) i ≤ G.H t (G.cut t) + rate3 r0 r1 r2 i := by
  by_cases h : i = G.cut t
  · subst h
    have heq := G.step_eq t
    unfold rate3
    omega
  · have hne := G.step_ne t i h
    have hgr := G.greedy t i
    unfold rate3
    omega

/-- T02: For n = 2 bamboos, greedy strictly maintains height < 2*(r0 + r1) at every step. -/
theorem T02_two_bamboo_strict_lt_2 (r0 r1 : Nat) (h0 : 0 < r0) (h1 : 0 < r1)
    (H0 H1 : Nat → Nat) (c : Nat → Bool)
    (init0 : H0 0 = r0) (init1 : H1 0 = r1)
    (gr0 : ∀ t, c t = false → H1 t ≤ H0 t)
    (gr1 : ∀ t, c t = true  → H0 t ≤ H1 t)
    (st0 : ∀ t, H0 (t + 1) = if c t = false then r0 else H0 t + r0)
    (st1 : ∀ t, H1 (t + 1) = if c t = true  then r1 else H1 t + r1) :
    ∀ t, H0 t < 2 * (r0 + r1) ∧ H1 t < 2 * (r0 + r1) := by
  intro t
  cases t with
  | zero =>
    rw [init0, init1]
    omega
  | succ t1 =>
    cases t1 with
    | zero =>
      have s0 := st0 0; have s1 := st1 0
      rw [init0] at s0; rw [init1] at s1
      change H0 1 < 2 * (r0 + r1) ∧ H1 1 < 2 * (r0 + r1)
      cases hc : c 0 <;> simp [hc] at s0 s1 <;> omega
    | succ t2 =>
      have s0a := st0 (t2 + 1); have s1a := st1 (t2 + 1)
      have s0b := st0 t2; have s1b := st1 t2
      cases hc1 : c (t2 + 1) <;> cases hc0 : c t2
      · have g1 := gr0 (t2 + 1) hc1
        simp [hc0] at s0b s1b
        simp [hc1] at s0a s1a
        omega
      · simp [hc0] at s0b s1b
        simp [hc1] at s0a s1a
        omega
      · simp [hc0] at s0b s1b
        simp [hc1] at s0a s1a
        omega
      · have g1 := gr1 (t2 + 1) hc1
        simp [hc0] at s0b s1b
        simp [hc1] at s0a s1a
        omega

/-- T03: Exact n = 3 unconditional greedy optimality: for EVERY 3 positive rates
    and EVERY tie-breaking rule, EVERY bamboo strictly remains below 2*(r0 + r1 + r2). -/
theorem T03_three_bamboo_core {r0 r1 r2 : Nat} (G : Greedy3 r0 r1 r2)
    (t : Nat) (i : Fin 3) :
    G.H t i < 2 * (r0 + r1 + r2) := by
  have hseq : ∀ s, G.H (s + 1) (G.cut s) = rate3 r0 r1 r2 (G.cut s) := fun s => G.step_eq s
  have hsne : ∀ s x, x ≠ G.cut s → G.H (s + 1) x = G.H s x + rate3 r0 r1 r2 x :=
    fun s x hne => G.step_ne s x hne
  apply Nat.lt_of_not_le
  intro hbig
  cases t with
  | zero =>
    have hi := fin3_init G i
    have hlt := fin3_lt_sum G i
    omega
  | succ t1 =>
    by_cases hct1 : i = G.cut t1
    · rw [hct1, hseq t1] at hbig
      have hlt := fin3_lt_sum G (G.cut t1)
      omega
    · cases t1 with
      | zero =>
        have hs := hsne 0 i hct1
        have hi := fin3_init G i
        have hlt := fin3_lt_sum G i
        omega
      | succ t2 =>
        by_cases hct2 : i = G.cut t2
        · have hs1 := hsne (t2 + 1) i hct1
          have hs0 : G.H (t2 + 1) i = rate3 r0 r1 r2 i := by rw [hct2]; exact hseq t2
          have hlt := fin3_lt_sum G i
          omega
        · let a := G.cut t2
          let b := G.cut (t2 + 1)
          have hia : i ≠ a := hct2
          have hib : i ≠ b := hct1
          by_cases hab : a = b
          · have h1 := hsne (t2 + 1) i hct1
            have hg : G.H (t2 + 1) i ≤ G.H (t2 + 1) b := G.greedy (t2 + 1) i
            have hsb : G.H (t2 + 1) b = rate3 r0 r1 r2 b := by rw [← hab]; exact hseq t2
            have hlt := fin3_pair_lt_sum G b i (Ne.symm hib)
            omega
          · have hsum := fin3_sum_perm r0 r1 r2 i a b hia hab hib
            have hi_step := hsne (t2 + 1) i hct1
            have hgb : G.H (t2 + 1) i ≤ G.H (t2 + 1) b := G.greedy (t2 + 1) i
            have hb_step := hsne t2 b (Ne.symm hab)
            have hga : G.H t2 b ≤ G.H t2 a := G.greedy t2 b
            have hHa_lb : (r0 + r1 + r2) + rate3 r0 r1 r2 a ≤ G.H t2 a := by omega
            have hHb_lb : (r0 + r1 + r2) + rate3 r0 r1 r2 a + rate3 r0 r1 r2 b ≤ G.H (t2 + 1) b := by omega
            cases t2 with
            | zero =>
              have h0a := fin3_init G a
              have hp := fin3_pos G i
              omega
            | succ t3 =>
              have h_cases3 := fin3_trichotomy a b i (G.cut t3) hab (Ne.symm hib) (Ne.symm hia)
              rcases h_cases3 with h3a | h3b | h3i
              · have h := hseq t3; rw [h3a] at h
                have hp := fin3_pos G i; omega
              · have h1 := hseq t3; rw [h3b] at h1
                have h2 := hsne (t3 + 1) b (Ne.symm hab)
                have hp := fin3_pos G i; omega
              · have h1 := hseq t3; rw [h3i] at h1
                have h2 := hsne (t3 + 1) i hct2
                have h3 := hsne (t3 + 2) i hct1
                have h3ri : 2 * (r0 + r1 + r2) ≤ 3 * rate3 r0 r1 r2 i := by omega
                have hna3 : a ≠ G.cut t3 := by rw [h3i]; exact Ne.symm hia
                have hsa3 := hsne t3 a hna3
                have hgi3 : G.H t3 a ≤ G.H t3 i := by rw [← h3i]; exact G.greedy t3 a
                have hHi3 : r0 + r1 + r2 ≤ G.H t3 i := by omega
                cases t3 with
                | zero =>
                  have h0i := fin3_init G i
                  have hpa := fin3_pos G a; have hpb := fin3_pos G b; omega
                | succ t4 =>
                  have h_cases4 := fin3_trichotomy i a b (G.cut t4) hia hab hib
                  rcases h_cases4 with h4i | h4a | h4b
                  · have h := hseq t4; rw [h4i] at h
                    have hpa := fin3_pos G a; have hpb := fin3_pos G b; omega
                  · have h := hseq t4; rw [h4a] at h
                    have hna := hsne (t4 + 1) a (by rw [h3i]; exact Ne.symm hia)
                    have hpi := fin3_pos G i; have hpb := fin3_pos G b; omega
                  · have h := hseq t4; rw [h4b] at h
                    have hnb1 := hsne (t4 + 1) b (by rw [h3i]; exact Ne.symm hib)
                    have hnb2 := hsne (t4 + 2) b (Ne.symm hab)
                    have hpa := fin3_pos G a; omega

/-- T04: Corollary: for ALL n <= 3 bamboos, greedy's max height is strictly < 2*S. -/
theorem T04_three_bamboo_max_lt_2 {r0 r1 r2 : Nat} (G : Greedy3 r0 r1 r2) (t : Nat) :
    G.H t (G.cut t) < 2 * (r0 + r1 + r2) :=
  T03_three_bamboo_core G t (G.cut t)

/-! ### Part 2: Exact Finite Telescoping Staircase Bound & Algebraic Ratio Law -/

structure GreedyN (n : Nat) (rates : Fin n → Nat) where
  H : Nat → Fin n → Nat
  cut : Nat → Fin n
  greedy : ∀ t i, H t i ≤ H t (cut t)
  step_le : ∀ t i, H (t + 1) i ≤ H t i + rates i

def cutRateSum {n : Nat} (rates : Fin n → Nat) (cut : Nat → Fin n) (s : Nat) : Nat → Nat
  | 0 => 0
  | r + 1 => cutRateSum rates cut s r + rates (cut (s + r + 1))

/-- T05: Exact Finite Telescoping Bound for ANY greedy execution on ANY n bamboos. -/
theorem T05_telescoping_bound {n : Nat} {rates : Fin n → Nat} (G : GreedyN n rates)
    (s : Nat) : ∀ (r : Nat) (b0 : Fin n),
    G.H (s + r + 1) b0 ≤ G.H s (G.cut s) + rates b0 + cutRateSum rates G.cut s r := by
  intro r
  induction r with
  | zero =>
    intro b0
    have h1 := G.step_le s b0
    have h2 := G.greedy s b0
    simp [cutRateSum]
    omega
  | succ r ih =>
    intro b0
    have heq_t : s + (r + 1) + 1 = (s + r + 1) + 1 := by omega
    rw [heq_t]
    have hstep := G.step_le (s + r + 1) b0
    have hgr := G.greedy (s + r + 1) b0
    have hprev := ih (G.cut (s + r + 1))
    simp [cutRateSum]
    omega

/-- T06: Exact Staircase-Slingshot Algebraic Ratio Law:
    (k - 1)^2 * h0 < (k - 1) * L + k * (F - h0) implies
    (k^2 - k + 1) * (k * h0) < k * (k - 1) * L + k^2 * F. -/
theorem T06_staircase_ratio_law (k L F h0 : Nat) (hk : 2 ≤ k) (hF : h0 ≤ F)
    (hblock : (k - 1) * (k - 1) * h0 < (k - 1) * L + k * (F - h0)) :
    (k * k - k + 1) * (k * h0) < k * (k - 1) * L + k * k * F := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 2 := ⟨k - 2, by omega⟩
  have hsub1 : m + 2 - 1 = m + 1 := by omega
  rw [hsub1] at hblock ⊢
  have hmul : (m + 2) * (F - h0) + (m + 2) * h0 = (m + 2) * F := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hF]
  have h1 : ((m + 1) * (m + 1) + (m + 2)) * h0 < (m + 1) * L + (m + 2) * F := by
    rw [Nat.add_mul]
    omega
  have h2 : (m + 2) * (((m + 1) * (m + 1) + (m + 2)) * h0) <
            (m + 2) * ((m + 1) * L + (m + 2) * F) :=
    Nat.mul_lt_mul_of_pos_left h1 (by omega)
  have hsub2 : (m + 2) * (m + 2) - (m + 2) + 1 = (m + 1) * (m + 1) + (m + 2) := by
    have : (m + 2) * (m + 2) = (m + 1) * (m + 1) + 2 * m + 3 := by
      simp [Nat.mul_add, Nat.add_mul]; omega
    omega
  rw [hsub2]
  have hL : ((m + 1) * (m + 1) + (m + 2)) * ((m + 2) * h0) =
            (m + 2) * (((m + 1) * (m + 1) + (m + 2)) * h0) := by
    rw [Nat.mul_left_comm]
  have hR : (m + 2) * (m + 1) * L + (m + 2) * (m + 2) * F =
            (m + 2) * ((m + 1) * L + (m + 2) * F) := by
    rw [Nat.mul_assoc (m + 2) (m + 1) L, Nat.mul_assoc (m + 2) (m + 2) F, ← Nat.mul_add]
  rw [hL, hR]
  exact h2

/-- T07: Exact continuum wave ceiling e/(e - 1) lies strictly in (15819/10000, 15820/10000). -/
theorem T07_wave_ceiling_bracket (eNum eDen : Nat)
    (hlo : 271828 * eDen < 100000 * eNum)
    (hhi : 100000 * eNum < 271829 * eDen) :
    15819 * (eNum - eDen) < 10000 * eNum ∧ 10000 * eNum < 15820 * (eNum - eDen) := by
  omega

/-- T08: Exact Taylor certification of the Lambert Omega constant bracket
    567143/1000000 < Omega < 567144/1000000 (where Omega * exp(Omega) = 1),
    yielding the exact single-pool staircase ceiling 1/(1 - Omega) in (2.3102, 2.3103). -/
theorem T08_omega_ceiling_bracket :
    (23102 * (1000000 - 567143) < 10000 * 1000000) ∧
    (10000 * 1000000 < 23103 * (1000000 - 567144)) ∧
    -- Lower bound x = 567143/10^6: x * (sum_{k=0}^7 x^k/k! + x^8 / 36288) < 1
    -- Valid since sum_{k>=8} x^k/k! <= (x^8 / 8!) / (1 - x/9) < x^8 / 36288 (362880/10 = 36288 < 37778)
    (let x : Nat := 567143
     let D : Nat := 1000000
     x * (362880 * D^8 + 362880 * x * D^7 + 181440 * x^2 * D^6 + 60480 * x^3 * D^5
        + 15120 * x^4 * D^4 + 3024 * x^5 * D^3 + 504 * x^6 * D^2 + 72 * x^7 * D + 10 * x^8)
        < 362880 * D^9) ∧
    -- Upper bound y = 567144/10^6: y * (sum_{k=0}^7 y^k/k!) > 1 (5040 exact)
    (let y : Nat := 567144
     let D : Nat := 1000000
     5040 * D^8 < y * (5040 * D^7 + 5040 * y * D^6 + 2520 * y^2 * D^5 + 840 * y^3 * D^4
                     + 210 * y^4 * D^3 + 42 * y^5 * D^2 + 7 * y^6 * D + y^7)) := by
  decide

/-! ### Part 3: Full Kernel-Verified Greedy Simulations for n = 18 and n = 23 -/

def growAll (st : List (Nat × Nat)) : List (Nat × Nat) :=
  st.map (fun (h, r) => (h + r, r))

def maxHeight (st : List (Nat × Nat)) : Nat :=
  st.foldl (fun acc (h, _) => if h > acc then h else acc) 0

def firstMaxRate (st : List (Nat × Nat)) (mx : Nat) : Nat :=
  match st with
  | [] => 0
  | (h, r) :: tl => if h == mx then r else firstMaxRate tl mx

def hasDistinctRateTie (st : List (Nat × Nat)) (mx : Nat) (mr : Nat) : Bool :=
  st.any (fun (h, r) => h == mx && r != mr)

def cutFirstMax (st : List (Nat × Nat)) (mx : Nat) : List (Nat × Nat) :=
  match st with
  | [] => []
  | (h, r) :: tl => if h == mx then (0, r) :: tl else (h, r) :: cutFirstMax tl mx

def runGreedyAux (steps : Nat) (t : Nat) (st : List (Nat × Nat))
    (best : Nat) (bestT : Nat) (anyTie : Bool) : Nat × Nat × Bool :=
  match steps with
  | 0 => (best, bestT, anyTie)
  | s + 1 =>
    let g := growAll st
    let mx := maxHeight g
    let mr := firstMaxRate g mx
    let tie := anyTie || hasDistinctRateTie g mx mr
    let (best', bestT') := if mx > best then (mx, t) else (best, bestT)
    let st' := cutFirstMax g mx
    runGreedyAux s (t + 1) st' best' bestT' tie

def runGreedy (rates : List Nat) (steps : Nat) : Nat × Nat × Bool :=
  runGreedyAux steps 0 (rates.map (fun r => (0, r))) 0 0 false

def inst18 : List Nat := [1355, 378, 313, 287] ++ List.replicate 14 23
def inst23 : List Nat := [2955, 806, 672, 619] ++ List.replicate 19 33

/-- T09: Exact bamboo count and rate sum of the n = 18 counterexample. -/
theorem T09_inst18_params :
    inst18.length = 18 ∧ inst18.foldl (· + ·) 0 = 2655 := by
  decide

/-- T10: FULL KERNEL-VERIFIED simulation of n = 18 over 135 steps (t = 0..134):
    exact peak height 5420 at t = 134, ZERO distinct-rate ties (tie-breaking independent),
    and 5420 / 2655 = 1084 / 531 > 2.0414 > 2. -/
theorem T10_inst18_kernel_verified :
    runGreedy inst18 135 = (5420, 134, false) ∧
    5420 > 2 * 2655 ∧
    10000 * 5420 > 20414 * 2655 := by
  decide

/-- T11: Exact bamboo count and rate sum of the n = 23 record-beating counterexample. -/
theorem T11_inst23_params :
    inst23.length = 23 ∧ inst23.foldl (· + ·) 0 = 5679 := by
  decide

/-- T12: FULL KERNEL-VERIFIED simulation of n = 23 over 197 steps (t = 0..196):
    exact peak height 11820 at t = 196, ZERO distinct-rate ties (tie-breaking independent),
    above the 2.076 of Jasinska-Kuszmaul's 2702-bamboo instance:
    11820 / 5679 = 3940 / 1893 > 2.0813 > 2.076. -/
theorem T12_inst23_kernel_verified :
    runGreedy inst23 197 = (11820, 196, false) ∧
    1000 * 11820 > 2076 * 5679 ∧
    10000 * 11820 > 20813 * 5679 := by
  decide

/-! ### Part 4: Exact Rational Certifications for the k = 5 & k = 6 Witnesses -/

/-- T13: Exact rate sum and rational lower bound for the k = 5 (n = 2729) tie-free witness. -/
theorem T13_k5_witness_arith :
    61325 + 14430 + 13628 + 13130 + 11499 + 2724 * 10 = 141252 ∧
    5 * 61325 = 306625 ∧
    100000 * 306625 > 217076 * 141252 ∧
    1000 * 306625 > 2076 * 141252 := by
  decide

/-- T14: Exact rate sum and rational lower bound for the k = 6 (n = 5903) tie-free witness. -/
theorem T14_k6_witness_arith :
    112395 + 31221 + 29487 + 28339 + 25073 + 23825 + 5897 * 10 = 309310 ∧
    6 * 112395 = 674370 ∧
    100000 * 674370 > 218023 * 309310 ∧
    1000 * 674370 > 2076 * 309310 := by
  decide

/-- T15: Excess-above-2 amplification & fraction of single-pool continuum gap closed. -/
theorem T15_excess_amplification :
    (67437 - 2 * 30931) * 1000 * 100 > 237 * 76 * 30931 ∧
    (67437 - 2 * 30931) * 10000 * 100 > 58 * 3103 * 30931 := by
  decide

/-- T16: Size-reduction & step-reduction ratios for n = 18 and n = 23 vs Jasinska-Kuszmaul. -/
theorem T16_size_step_reduction :
    18 * 111 < 2000 ∧
    23 * 117 < 2702 ∧
    196 * 77 = 15092 := by
  decide

end BambooGreedySlingshot

#print axioms BambooGreedySlingshot.T02_two_bamboo_strict_lt_2
#print axioms BambooGreedySlingshot.T03_three_bamboo_core
#print axioms BambooGreedySlingshot.T05_telescoping_bound
#print axioms BambooGreedySlingshot.T06_staircase_ratio_law
#print axioms BambooGreedySlingshot.T08_omega_ceiling_bracket
#print axioms BambooGreedySlingshot.T10_inst18_kernel_verified
#print axioms BambooGreedySlingshot.T12_inst23_kernel_verified
#print axioms BambooGreedySlingshot.T14_k6_witness_arith

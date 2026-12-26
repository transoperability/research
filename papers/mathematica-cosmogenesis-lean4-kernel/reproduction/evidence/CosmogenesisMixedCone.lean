/- Integer polynomial identities and finite atomic-moment inequalities on signed split domains. -/

namespace CosmogenesisMixedCone

/-! ## Part 0: Int Ring & Positivity Helpers (Init-only) -/

theorem mul_sq_nonneg (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -a := by omega
    have hsq : a * a = (-a) * (-a) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hsq]
    exact Int.mul_nonneg hn hn

theorem sq_le_sq_of_abs_le {x D : Int} (hlo : -D ≤ x) (hhi : x ≤ D) : x * x ≤ D * D := by
  have h1 : 0 ≤ D - x := by omega
  have h2 : 0 ≤ D + x := by omega
  have hprod : 0 ≤ (D - x) * (D + x) := Int.mul_nonneg h1 h2
  have hid : (D - x) * (D + x) = D * D - x * x := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm x D]
    omega
  omega

theorem one_le_sq_of_one_le {n : Int} (hn : 1 ≤ n) : 1 ≤ n * n := by
  have h : (1 : Int) * 1 ≤ n * n := Int.mul_le_mul hn hn (by omega) (by omega)
  omega

/-! ## Part 1: Cleared-Denominator Gap-Root SOS Identity (earlier C4 Upgrade) -/

theorem gap_root_exact_sos_identity (x a r1 r2 : Int) :
    a * a * ((x + r1) * (x + r2)) =
      (r1 * (a - r2) + r2 * (a - r1)) * (x * (x + a)) +
      (a - r1) * (a - r2) * (x * x) +
      (r1 * r2) * ((x + a) * (x + a)) := by
  have hL : a * a * ((x + r1) * (x + r2)) =
      a * a * (x * x) + (a * a * r1) * x + (a * a * r2) * x + a * a * (r1 * r2) := by
    simp only [Int.add_mul, Int.mul_add]
    have h1 : a * a * (x * x) = a * a * (x * x) := rfl
    have h2 : a * a * (x * r2) = a * a * r2 * x := by ac_rfl
    have h3 : a * a * (r1 * x) = a * a * r1 * x := by ac_rfl
    have h4 : a * a * (r1 * r2) = a * a * (r1 * r2) := rfl
    rw [h2, h3]
    omega
  have hR1 : (r1 * (a - r2) + r2 * (a - r1)) * (x * (x + a)) =
      r1 * a * (x * x) + r2 * a * (x * x) - 2 * (r1 * r2 * (x * x)) +
      (a * a * r1) * x + (a * a * r2) * x - 2 * (r1 * r2 * a * x) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have e1 : r1 * a * (x * a) = a * a * r1 * x := by ac_rfl
    have e2 : r2 * a * (x * a) = a * a * r2 * x := by ac_rfl
    have e3 : r1 * r2 * (x * x) = r1 * r2 * (x * x) := rfl
    have e4 : r2 * r1 * (x * x) = r1 * r2 * (x * x) := by ac_rfl
    have e5 : r1 * r2 * (x * a) = r1 * r2 * a * x := by ac_rfl
    have e6 : r2 * r1 * (x * a) = r1 * r2 * a * x := by ac_rfl
    have e7 : r1 * a * (x * x) = r1 * a * (x * x) := rfl
    have e8 : r2 * a * (x * x) = r2 * a * (x * x) := rfl
    rw [e1, e2, e4, e5, e6]
    omega
  have hR2 : (a - r1) * (a - r2) * (x * x) =
      a * a * (x * x) - r1 * a * (x * x) - r2 * a * (x * x) + r1 * r2 * (x * x) := by
    simp only [Int.sub_mul, Int.mul_sub]
    have e1 : a * r2 * (x * x) = r2 * a * (x * x) := by ac_rfl
    have e2 : r1 * a * (x * x) = r1 * a * (x * x) := rfl
    have e3 : r1 * r2 * (x * x) = r1 * r2 * (x * x) := rfl
    rw [e1]
    omega
  have hR3 : (r1 * r2) * ((x + a) * (x + a)) =
      r1 * r2 * (x * x) + 2 * (r1 * r2 * a * x) + a * a * (r1 * r2) := by
    simp only [Int.add_mul, Int.mul_add]
    have e1 : r1 * r2 * (x * a) = r1 * r2 * a * x := by ac_rfl
    have e2 : r1 * r2 * (a * x) = r1 * r2 * a * x := by ac_rfl
    have e3 : r1 * r2 * (a * a) = a * a * (r1 * r2) := by ac_rfl
    rw [e1, e2, e3]
    omega
  rw [hL, hR1, hR2, hR3]
  omega

theorem gap_root_coeff_complement (a r1 r2 : Int) :
    a * a - (r1 * (a - r2) + r2 * (a - r1)) = (a - r1) * (a - r2) + r1 * r2 := by
  simp only [Int.sub_mul, Int.mul_sub]
  have e1 : r2 * a = a * r2 := by ac_rfl
  have e2 : r2 * r1 = r1 * r2 := by ac_rfl
  rw [e1, e2]
  omega

theorem gap_root_coeff_bounds {a r1 r2 : Int}
    (hr1_lo : 0 ≤ r1) (hr1_hi : r1 ≤ a) (hr2_lo : 0 ≤ r2) (hr2_hi : r2 ≤ a) :
    0 ≤ r1 * (a - r2) + r2 * (a - r1) ∧
    r1 * (a - r2) + r2 * (a - r1) ≤ a * a ∧
    0 ≤ (a - r1) * (a - r2) ∧
    0 ≤ r1 * r2 := by
  have ha1 : 0 ≤ a - r1 := by omega
  have ha2 : 0 ≤ a - r2 := by omega
  have hc1 : 0 ≤ r1 * (a - r2) := Int.mul_nonneg hr1_lo ha2
  have hc2 : 0 ≤ r2 * (a - r1) := Int.mul_nonneg hr2_lo ha1
  have h12 : 0 ≤ (a - r1) * (a - r2) := Int.mul_nonneg ha1 ha2
  have hr12 : 0 ≤ r1 * r2 := Int.mul_nonneg hr1_lo hr2_lo
  have hcomp := gap_root_coeff_complement a r1 r2
  refine ⟨by omega, by omega, h12, hr12⟩

theorem gap_root_nonneg_on_Ka (x a r1 r2 : Int)
    (hr1_lo : 0 ≤ r1) (hr1_hi : r1 ≤ a) (hr2_lo : 0 ≤ r2) (hr2_hi : r2 ≤ a)
    (hx : 0 ≤ x * (x + a)) :
    0 ≤ a * a * ((x + r1) * (x + r2)) := by
  rw [gap_root_exact_sos_identity x a r1 r2]
  have hb := gap_root_coeff_bounds hr1_lo hr1_hi hr2_lo hr2_hi
  have t1 : 0 ≤ (r1 * (a - r2) + r2 * (a - r1)) * (x * (x + a)) :=
    Int.mul_nonneg hb.1 hx
  have t2 : 0 ≤ (a - r1) * (a - r2) * (x * x) :=
    Int.mul_nonneg hb.2.2.1 (mul_sq_nonneg x)
  have t3 : 0 ≤ (r1 * r2) * ((x + a) * (x + a)) :=
    Int.mul_nonneg hb.2.2.2 (mul_sq_nonneg (x + a))
  omega

/-! ## Part 2: Universal Discrete Measure Cauchy–Schwarz & Mixed Cone Bounds -/

def wsum (f : Int → Int) : List (Int × Int) → Int
  | [] => 0
  | (w, x) :: rest => w * f x + wsum f rest

def NonnegWeights : List (Int × Int) → Prop
  | [] => True
  | (w, _) :: rest => 0 ≤ w ∧ NonnegWeights rest

def SupportedOnScaledKa (A D : Int) : List (Int × Int) → Prop
  | [] => True
  | (_, x) :: rest => 0 ≤ x * (x + A) ∧ -D ≤ x ∧ x ≤ D ∧ SupportedOnScaledKa A D rest

def SupportedOnScaledPos (D : Int) : List (Int × Int) → Prop
  | [] => True
  | (_, x) :: rest => 0 ≤ x ∧ x ≤ D ∧ SupportedOnScaledPos D rest

theorem wsum_congr {f g : Int → Int} (μ : List (Int × Int)) (h : ∀ x, f x = g x) :
    wsum f μ = wsum g μ := by
  induction μ with
  | nil => rfl
  | cons hd rest ih =>
    rcases hd with ⟨w, x⟩
    simp only [wsum, h x, ih]

theorem wsum_add (f g : Int → Int) (μ : List (Int × Int)) :
    wsum (fun x => f x + g x) μ = wsum f μ + wsum g μ := by
  induction μ with
  | nil => simp [wsum]
  | cons hd rest ih =>
    rcases hd with ⟨w, x⟩
    simp only [wsum, Int.mul_add, ih]
    omega

theorem wsum_sub (f g : Int → Int) (μ : List (Int × Int)) :
    wsum (fun x => f x - g x) μ = wsum f μ - wsum g μ := by
  induction μ with
  | nil => simp [wsum]
  | cons hd rest ih =>
    rcases hd with ⟨w, x⟩
    simp only [wsum, Int.mul_sub, ih]
    omega

theorem wsum_const_mul (c : Int) (f : Int → Int) (μ : List (Int × Int)) :
    wsum (fun x => c * f x) μ = c * wsum f μ := by
  induction μ with
  | nil => simp [wsum]
  | cons hd rest ih =>
    rcases hd with ⟨w, x⟩
    simp only [wsum, Int.mul_add, ih]
    have hswap : w * (c * f x) = c * (w * f x) := by ac_rfl
    rw [hswap]

theorem wsum_nonneg {f : Int → Int} {μ : List (Int × Int)}
    (hw : NonnegWeights μ) (hf : ∀ x, 0 ≤ f x) : 0 ≤ wsum f μ := by
  induction μ with
  | nil => simp [wsum]
  | cons hd rest ih =>
    rcases hd with ⟨w, x⟩
    rcases hw with ⟨hw0, hrest⟩
    simp only [wsum]
    have hterm : 0 ≤ w * f x := Int.mul_nonneg hw0 (hf x)
    have hrec : 0 ≤ wsum f rest := ih hrest
    omega

theorem wsum_nonneg_on_Ka {A D : Int} {f : Int → Int} {μ : List (Int × Int)}
    (hw : NonnegWeights μ) (hs : SupportedOnScaledKa A D μ)
    (hf : ∀ x, 0 ≤ x * (x + A) → -D ≤ x → x ≤ D → 0 ≤ f x) :
    0 ≤ wsum f μ := by
  induction μ with
  | nil => simp [wsum]
  | cons hd rest ih =>
    rcases hd with ⟨w, x⟩
    rcases hw with ⟨hw0, hrest⟩
    rcases hs with ⟨hka, hlo, hhi, hsrest⟩
    simp only [wsum]
    have hterm : 0 ≤ w * f x := Int.mul_nonneg hw0 (hf x hka hlo hhi)
    have hrec : 0 ≤ wsum f rest := ih hrest hsrest
    omega

theorem wsum_nonneg_on_pos {D : Int} {f : Int → Int} {μ : List (Int × Int)}
    (hw : NonnegWeights μ) (hs : SupportedOnScaledPos D μ)
    (hf : ∀ x, 0 ≤ x → x ≤ D → 0 ≤ f x) :
    0 ≤ wsum f μ := by
  induction μ with
  | nil => simp [wsum]
  | cons hd rest ih =>
    rcases hd with ⟨w, x⟩
    rcases hw with ⟨hw0, hrest⟩
    rcases hs with ⟨h0, hhi, hsrest⟩
    simp only [wsum]
    have hterm : 0 ≤ w * f x := Int.mul_nonneg hw0 (hf x h0 hhi)
    have hrec : 0 ≤ wsum f rest := ih hrest hsrest
    omega

def mom3 (μ : List (Int × Int)) : Int := wsum (fun x => x * x) μ
def mom4 (μ : List (Int × Int)) : Int := wsum (fun x => x * x * x) μ
def mom5 (μ : List (Int × Int)) : Int := wsum (fun x => x * x * x * x) μ

theorem cauchy_schwarz_quad_form (x : Int) (μ : List (Int × Int)) (hw : NonnegWeights μ) :
    0 ≤ (x * x * x * x) * mom3 μ - (2 * x * x * x) * mom4 μ + (x * x) * mom5 μ := by
  have hnonneg : 0 ≤ wsum (fun y => x * x * y * y * (x - y) * (x - y)) μ := by
    apply wsum_nonneg hw
    intro y
    have hxy : 0 ≤ (x * y * (x - y)) * (x * y * (x - y)) := mul_sq_nonneg _
    have heq : x * x * y * y * (x - y) * (x - y) = (x * y * (x - y)) * (x * y * (x - y)) := by
      ac_rfl
    rw [heq]
    exact hxy
  have hpt : ∀ y : Int,
      x * x * y * y * (x - y) * (x - y) =
      ((x * x * x * x) * (y * y) - (2 * x * x * x) * (y * y * y)) + (x * x) * (y * y * y * y) := by
    intro y
    simp only [Int.mul_sub, Int.sub_mul]
    have e1 : x * x * y * y * x * x = (x * x * x * x) * (y * y) := by ac_rfl
    have e2 : x * x * y * y * y * x = x * x * x * (y * y * y) := by ac_rfl
    have e3 : x * x * y * y * x * y = x * x * x * (y * y * y) := by ac_rfl
    have e4 : x * x * y * y * y * y = (x * x) * (y * y * y * y) := by ac_rfl
    have e2x : 2 * x * x * x * (y * y * y) =
        x * x * x * (y * y * y) + x * x * x * (y * y * y) := by
      have h2 : (2 : Int) * x = x + x := by omega
      have h2' : 2 * x * x * x = x * x * x + x * x * x := by
        rw [h2, Int.add_mul, Int.add_mul]
      rw [h2', Int.add_mul]
    rw [e1, e2, e3, e4, e2x]
    omega
  have hid :
      wsum (fun y => x * x * y * y * (x - y) * (x - y)) μ =
      (x * x * x * x) * mom3 μ - (2 * x * x * x) * mom4 μ + (x * x) * mom5 μ := by
    rw [wsum_congr μ hpt]
    rw [wsum_add, wsum_sub, wsum_const_mul, wsum_const_mul, wsum_const_mul]
    rfl
  omega

theorem cauchy_schwarz_moments_universal (μ : List (Int × Int)) (hw : NonnegWeights μ) :
    mom4 μ * mom4 μ ≤ mom3 μ * mom5 μ := by
  induction μ with
  | nil => simp [mom3, mom4, mom5, wsum]
  | cons hd rest ih =>
    rcases hd with ⟨w, x⟩
    rcases hw with ⟨hw0, hrest⟩
    have ih' := ih hrest
    have hcs := cauchy_schwarz_quad_form x rest hrest
    have hmul : 0 ≤ w * ((x * x * x * x) * mom3 rest - (2 * x * x * x) * mom4 rest + (x * x) * mom5 rest) :=
      Int.mul_nonneg hw0 hcs
    simp only [mom3, mom4, mom5, wsum]
    have hprod1 :
        (w * (x * x) + mom3 rest) * (w * (x * x * x * x) + mom5 rest) =
        w * w * (x * x * x * x * x * x) +
        w * ((x * x) * mom5 rest) +
        w * ((x * x * x * x) * mom3 rest) +
        mom3 rest * mom5 rest := by
      simp only [mom3, mom5, Int.add_mul, Int.mul_add]
      have e1 : w * (x * x) * (w * (x * x * x * x)) = w * w * (x * x * x * x * x * x) := by ac_rfl
      have e2 : w * (x * x) * wsum (fun x => x * x * x * x) rest =
          w * ((x * x) * wsum (fun x => x * x * x * x) rest) := by ac_rfl
      have e3 : wsum (fun x => x * x) rest * (w * (x * x * x * x)) =
          w * ((x * x * x * x) * wsum (fun x => x * x) rest) := by ac_rfl
      rw [e1, e2, e3]
      omega
    have hprod2 :
        (w * (x * x * x) + mom4 rest) * (w * (x * x * x) + mom4 rest) =
        w * w * (x * x * x * x * x * x) +
        w * ((x * x * x) * mom4 rest) +
        w * ((x * x * x) * mom4 rest) +
        mom4 rest * mom4 rest := by
      simp only [mom4, Int.add_mul, Int.mul_add]
      have e1 : w * (x * x * x) * (w * (x * x * x)) = w * w * (x * x * x * x * x * x) := by ac_rfl
      have e2 : w * (x * x * x) * wsum (fun x => x * x * x) rest =
          w * ((x * x * x) * wsum (fun x => x * x * x) rest) := by ac_rfl
      have e3 : wsum (fun x => x * x * x) rest * (w * (x * x * x)) =
          w * ((x * x * x) * wsum (fun x => x * x * x) rest) := by ac_rfl
      rw [e1, e2, e3]
      omega
    have hmul2 :
        w * ((x * x * x * x) * mom3 rest - (2 * x * x * x) * mom4 rest + (x * x) * mom5 rest) =
        w * ((x * x * x * x) * mom3 rest) -
        w * ((x * x * x) * mom4 rest) -
        w * ((x * x * x) * mom4 rest) +
        w * ((x * x) * mom5 rest) := by
      have h2x : (2 * x * x * x) * mom4 rest = (x * x * x) * mom4 rest + (x * x * x) * mom4 rest := by
        have h2 : (2 : Int) * x = x + x := by omega
        have h2' : 2 * x * x * x = x * x * x + x * x * x := by
          rw [h2, Int.add_mul, Int.add_mul]
        rw [h2', Int.add_mul]
      rw [h2x]
      simp only [Int.mul_add, Int.mul_sub]
      omega
    have hdiff :
        (w * (x * x) + mom3 rest) * (w * (x * x * x * x) + mom5 rest) -
        (w * (x * x * x) + mom4 rest) * (w * (x * x * x) + mom4 rest) =
        (mom3 rest * mom5 rest - mom4 rest * mom4 rest) +
        w * ((x * x * x * x) * mom3 rest - (2 * x * x * x) * mom4 rest + (x * x) * mom5 rest) := by
      rw [hprod1, hprod2, hmul2]
      simp only [mom3, mom4, mom5]
      omega
    have hpos :
        0 ≤ (w * (x * x) + mom3 rest) * (w * (x * x * x * x) + mom5 rest) -
            (w * (x * x * x) + mom4 rest) * (w * (x * x * x) + mom4 rest) := by
      rw [hdiff]
      simp only [mom3, mom4, mom5] at ih' hmul ⊢
      omega
    exact Int.sub_nonneg.mp hpos

theorem mixed_cone_all_three_bounds_universal {A D : Int} (μ : List (Int × Int))
    (hw : NonnegWeights μ) (hs : SupportedOnScaledKa A D μ) :
    mom4 μ * mom4 μ ≤ mom3 μ * mom5 μ ∧
    0 ≤ mom5 μ + A * mom4 μ ∧
    0 ≤ mom5 μ ∧
    mom5 μ ≤ D * D * mom3 μ := by
  have hcs := cauchy_schwarz_moments_universal μ hw
  have hg5 : 0 ≤ mom5 μ := by
    apply wsum_nonneg hw
    intro x
    have : x * x * x * x = (x * x) * (x * x) := by ac_rfl
    rw [this]
    exact mul_sq_nonneg (x * x)
  have hloc_pt : ∀ x : Int, x * x * (x * (x + A)) = x * x * x * x + A * (x * x * x) := by
    intro x
    rw [Int.mul_add, Int.mul_add]
    have e1 : x * x * (x * x) = x * x * x * x := by ac_rfl
    have e2 : x * x * (x * A) = A * (x * x * x) := by ac_rfl
    rw [e1, e2]
  have hloc_eq : wsum (fun x => x * x * (x * (x + A))) μ = mom5 μ + A * mom4 μ := by
    rw [wsum_congr μ hloc_pt, wsum_add, wsum_const_mul]
    rfl
  have hloc : 0 ≤ mom5 μ + A * mom4 μ := by
    rw [← hloc_eq]
    apply wsum_nonneg_on_Ka hw hs
    intro x hka _ _
    exact Int.mul_nonneg (mul_sq_nonneg x) hka
  have hmono_pt : ∀ x : Int, x * x * (D * D - x * x) = (D * D) * (x * x) - x * x * x * x := by
    intro x
    rw [Int.mul_sub]
    have e1 : x * x * (D * D) = (D * D) * (x * x) := by ac_rfl
    have e2 : x * x * (x * x) = x * x * x * x := by ac_rfl
    rw [e1, e2]
  have hmono_eq : wsum (fun x => x * x * (D * D - x * x)) μ = D * D * mom3 μ - mom5 μ := by
    rw [wsum_congr μ hmono_pt, wsum_sub, wsum_const_mul]
    rfl
  have hmono : 0 ≤ D * D * mom3 μ - mom5 μ := by
    rw [← hmono_eq]
    apply wsum_nonneg_on_Ka hw hs
    intro x _ hlo hhi
    have hsq := sq_le_sq_of_abs_le hlo hhi
    exact Int.mul_nonneg (mul_sq_nonneg x) (Int.sub_nonneg.mpr hsq)
  exact ⟨hcs, hloc, hg5, Int.sub_nonneg.mp hmono⟩

/-! ## Part 3: Universal Multi-Pole Annihilation Master Key (earlier §5) -/

def polyEval : List Int → Int → Int
  | [], _ => 1
  | r :: rs, x => (x + r) * polyEval rs x

def annihilatePoles (roots : List Int) : List (Int × Int) → List (Int × Int)
  | [] => []
  | (w, x) :: rest =>
    let p := polyEval roots x
    if p = 0 then annihilatePoles roots rest
    else (w * p, x) :: annihilatePoles roots rest

theorem polyEval_nonneg_of_nonneg (roots : List Int) (x : Int)
    (hroots : ∀ r, r ∈ roots → 0 ≤ r) (hx : 0 ≤ x) :
    0 ≤ polyEval roots x := by
  induction roots with
  | nil => simp [polyEval]
  | cons r rs ih =>
    have hr : 0 ≤ r := hroots r (List.Mem.head _)
    have hrs : 0 ≤ polyEval rs x := ih (fun q hq => hroots q (List.Mem.tail _ hq))
    simp only [polyEval]
    exact Int.mul_nonneg (by omega) hrs

theorem annihilator_eval_zero_at_root (roots : List Int) (r : Int) (hr : r ∈ roots) :
    polyEval roots (-r) = 0 := by
  induction roots with
  | nil => cases hr
  | cons r0 rs ih =>
    simp only [polyEval]
    cases hr with
    | head =>
      have hz : -r + r = 0 := by omega
      rw [hz, Int.zero_mul]
    | tail _ htail =>
      rw [ih htail, Int.mul_zero]

theorem annihilatePoles_nonneg_and_supported {D : Int} (roots : List Int)
    (μ : List (Int × Int)) (hw : NonnegWeights μ)
    (hroots : ∀ r, r ∈ roots → 0 ≤ r)
    (hs : ∀ w x, (w, x) ∈ μ → ((0 ≤ x ∧ x ≤ D) ∨ (∃ r, r ∈ roots ∧ x = -r))) :
    NonnegWeights (annihilatePoles roots μ) ∧
    SupportedOnScaledPos D (annihilatePoles roots μ) := by
  induction μ with
  | nil => simp [annihilatePoles, NonnegWeights, SupportedOnScaledPos]
  | cons hd rest ih =>
    rcases hd with ⟨w, x⟩
    rcases hw with ⟨hw0, hrest⟩
    have ih' := ih hrest (fun w' x' hmem => hs w' x' (List.Mem.tail _ hmem))
    have hcase := hs w x (List.Mem.head _)
    simp only [annihilatePoles]
    rcases hcase with ⟨hx0, hxD⟩ | ⟨r, hr, rfl⟩
    · by_cases hp : polyEval roots x = 0
      · simp [hp, ih']
      · simp only [hp, ↓reduceIte, NonnegWeights, SupportedOnScaledPos]
        have hpx : 0 ≤ polyEval roots x := polyEval_nonneg_of_nonneg roots x hroots hx0
        exact ⟨⟨Int.mul_nonneg hw0 hpx, ih'.1⟩, ⟨hx0, hxD, ih'.2⟩⟩
    · have hz := annihilator_eval_zero_at_root roots r hr
      simp [hz, ih']

theorem annihilated_cauchy_and_hausdorff_universal {D : Int} (roots : List Int)
    (μ : List (Int × Int)) (hw : NonnegWeights μ)
    (hroots : ∀ r, r ∈ roots → 0 ≤ r)
    (hs : ∀ w x, (w, x) ∈ μ → ((0 ≤ x ∧ x ≤ D) ∨ (∃ r, r ∈ roots ∧ x = -r))) :
    let ν := annihilatePoles roots μ
    mom4 ν * mom4 ν ≤ mom3 ν * mom5 ν ∧
    0 ≤ mom3 ν ∧
    0 ≤ mom4 ν ∧
    0 ≤ mom5 ν ∧
    mom4 ν ≤ D * mom3 ν ∧
    mom5 ν ≤ D * mom4 ν := by
  intro ν
  have hns := annihilatePoles_nonneg_and_supported roots μ hw hroots hs
  have hwν : NonnegWeights ν := hns.1
  have hsν : SupportedOnScaledPos D ν := hns.2
  have hcs := cauchy_schwarz_moments_universal ν hwν
  have hm3 : 0 ≤ mom3 ν := by
    apply wsum_nonneg hwν
    intro x
    exact mul_sq_nonneg x
  have hm4 : 0 ≤ mom4 ν := by
    apply wsum_nonneg_on_pos hwν hsν
    intro x hx0 _
    exact Int.mul_nonneg (mul_sq_nonneg x) hx0
  have hm5 : 0 ≤ mom5 ν := by
    apply wsum_nonneg hwν
    intro x
    have : x * x * x * x = (x * x) * (x * x) := by ac_rfl
    rw [this]
    exact mul_sq_nonneg (x * x)
  have hm4_pt : ∀ x : Int, x * x * (D - x) = D * (x * x) - x * x * x := by
    intro x
    rw [Int.mul_sub]
    have e1 : x * x * D = D * (x * x) := by ac_rfl
    rw [e1]
  have hm4_bound : 0 ≤ wsum (fun x => x * x * (D - x)) ν := by
    apply wsum_nonneg_on_pos hwν hsν
    intro x _ hxD
    exact Int.mul_nonneg (mul_sq_nonneg x) (by omega)
  have hm4_eq : wsum (fun x => x * x * (D - x)) ν = D * mom3 ν - mom4 ν := by
    rw [wsum_congr ν hm4_pt, wsum_sub, wsum_const_mul]
    rfl
  have hm5_pt : ∀ x : Int, x * x * x * (D - x) = D * (x * x * x) - x * x * x * x := by
    intro x
    rw [Int.mul_sub]
    have e1 : x * x * x * D = D * (x * x * x) := by ac_rfl
    rw [e1]
  have hm5_bound : 0 ≤ wsum (fun x => x * x * x * (D - x)) ν := by
    apply wsum_nonneg_on_pos hwν hsν
    intro x hx0 hxD
    exact Int.mul_nonneg (Int.mul_nonneg (mul_sq_nonneg x) hx0) (by omega)
  have hm5_eq : wsum (fun x => x * x * x * (D - x)) ν = D * mom4 ν - mom5 ν := by
    rw [wsum_congr ν hm5_pt, wsum_sub, wsum_const_mul]
    rfl
  exact ⟨hcs, hm3, hm4, hm5, by omega, by omega⟩

/-! ## Part 4: earlier §4 Gaussian Mixing Counterexample (Degree-6 Localizer) -/

theorem gaussian_counterexample_decide :
    let g3 : Int := 16
    let g4 : Int := 0
    let g5 : Int := 4
    let g6 : Int := 0
    let g7 : Int := 1
    (g4 * g4 ≤ g3 * g5) ∧
    (0 ≤ g5 + g4) ∧
    (0 ≤ g5 ∧ g5 ≤ g3) ∧
    (g5 * g5 ≤ g3 * g7) ∧
    ((g5 + g4) * (g7 + g6) - (g6 + g5) * (g6 + g5) < 0) := by
  decide

/-! ## Part 5: Universal Continuous Bernstein-Basis Proof of earlier C6 -/

def c6_h1 : Int := 0
def c6_h2 : Int := 1368
def c6_h3 : Int := -108
def c6_h4 : Int := 434
def c6_h5 : Int := -95

def c6_r1 (p q : Int) : Int := c6_h2 * q + c6_h1 * p
def c6_r2 (p q : Int) : Int := c6_h3 * q + c6_h2 * p
def c6_r3 (p q : Int) : Int := c6_h4 * q + c6_h3 * p
def c6_r4 (p q : Int) : Int := c6_h5 * q + c6_h4 * p

def c6_f1 (p q : Int) : Int := (-1871424) * (p * p) + 147744 * (p * q) + 582048 * (q * q)
def c6_f2 (p q : Int) : Int := 582048 * (p * p) + (-83088) * (p * q) + (-178096) * (q * q)

private theorem quad_expand (a1 b1 a2 b2 p q : Int) :
    (a1 * q + b1 * p) * (a2 * q + b2 * p) =
      (b1 * b2) * (p * p) + (a1 * b2 + b1 * a2) * (p * q) + (a1 * a2) * (q * q) := by
  have h1 : (a1 * q + b1 * p) * (a2 * q + b2 * p) =
      b1 * p * (b2 * p) + (a1 * q * (b2 * p) + b1 * p * (a2 * q)) + a1 * q * (a2 * q) := by
    simp only [Int.add_mul, Int.mul_add]
    omega
  have tpp : b1 * p * (b2 * p) = (b1 * b2) * (p * p) := by ac_rfl
  have tpq : a1 * q * (b2 * p) + b1 * p * (a2 * q) = (a1 * b2 + b1 * a2) * (p * q) := by
    rw [Int.add_mul]
    have hA : a1 * q * (b2 * p) = a1 * b2 * (p * q) := by ac_rfl
    have hB : b1 * p * (a2 * q) = b1 * a2 * (p * q) := by ac_rfl
    rw [hA, hB]
  have tqq : a1 * q * (a2 * q) = (a1 * a2) * (q * q) := by ac_rfl
  rw [h1, tpp, tpq, tqq]

theorem c6_minor1_eq_f1 (p q : Int) :
    c6_r1 p q * c6_r3 p q - c6_r2 p q * c6_r2 p q = c6_f1 p q := by
  simp only [c6_r1, c6_r2, c6_r3, c6_f1]
  rw [quad_expand c6_h2 c6_h1 c6_h4 c6_h3 p q]
  rw [quad_expand c6_h3 c6_h2 c6_h3 c6_h2 p q]
  have kpp : c6_h1 * c6_h3 - c6_h2 * c6_h2 = -1871424 := by decide
  have kpq : (c6_h2 * c6_h3 + c6_h1 * c6_h4) - (c6_h3 * c6_h2 + c6_h2 * c6_h3) = 147744 := by decide
  have kqq : c6_h2 * c6_h4 - c6_h3 * c6_h3 = 582048 := by decide
  rw [← kpp, ← kpq, ← kqq]
  simp only [Int.sub_mul]
  omega

theorem c6_minor2_eq_f2 (p q : Int) :
    c6_r2 p q * c6_r4 p q - c6_r3 p q * c6_r3 p q = c6_f2 p q := by
  simp only [c6_r2, c6_r3, c6_r4, c6_f2]
  rw [quad_expand c6_h3 c6_h2 c6_h5 c6_h4 p q]
  rw [quad_expand c6_h4 c6_h3 c6_h4 c6_h3 p q]
  have kpp : c6_h2 * c6_h4 - c6_h3 * c6_h3 = 582048 := by decide
  have kpq : (c6_h3 * c6_h4 + c6_h2 * c6_h5) - (c6_h4 * c6_h3 + c6_h3 * c6_h4) = -83088 := by decide
  have kqq : c6_h3 * c6_h5 - c6_h4 * c6_h4 = -178096 := by decide
  rw [← kpp, ← kpq, ← kqq]
  simp only [Int.sub_mul]
  omega

private theorem quad_pq (a b d e p q : Int) :
    (a * p + b * q) * (d * p + e * q) =
      (a * d) * (p * p) + (a * e + b * d) * (p * q) + (b * e) * (q * q) := by
  have hswap1 : a * p + b * q = b * q + a * p := Int.add_comm _ _
  have hswap2 : d * p + e * q = e * q + d * p := Int.add_comm _ _
  rw [hswap1, hswap2, quad_expand b a e d p q, Int.add_comm (b * d) (a * e)]

private theorem bernstein_quad_expand (c1 c2 c3 a b d e p q : Int) :
    c1 * ((a * p + b * q) * (a * p + b * q)) +
    c2 * ((a * p + b * q) * (d * p + e * q)) +
    c3 * ((d * p + e * q) * (d * p + e * q)) =
      (c1 * (a * a) + c2 * (a * d) + c3 * (d * d)) * (p * p) +
      (c1 * (2 * a * b) + c2 * (a * e + b * d) + c3 * (2 * d * e)) * (p * q) +
      (c1 * (b * b) + c2 * (b * e) + c3 * (e * e)) * (q * q) := by
  have q1 : (a * p + b * q) * (a * p + b * q) =
      (a * a) * (p * p) + (2 * a * b) * (p * q) + (b * b) * (q * q) := by
    rw [quad_pq a b a b p q]
    have hmid : a * b + b * a = 2 * a * b := by
      rw [Int.mul_comm b a]
      have h2 : (2 : Int) * a = a + a := by omega
      rw [h2, Int.add_mul]
    rw [hmid]
  have q2 : (a * p + b * q) * (d * p + e * q) =
      (a * d) * (p * p) + (a * e + b * d) * (p * q) + (b * e) * (q * q) :=
    quad_pq a b d e p q
  have q3 : (d * p + e * q) * (d * p + e * q) =
      (d * d) * (p * p) + (2 * d * e) * (p * q) + (e * e) * (q * q) := by
    rw [quad_pq d e d e p q]
    have hmid : d * e + e * d = 2 * d * e := by
      rw [Int.mul_comm e d]
      have h2 : (2 : Int) * d = d + d := by omega
      rw [h2, Int.add_mul]
    rw [hmid]
  rw [q1, q2, q3]
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc]
  omega

theorem c6_f1_bernstein (p q : Int) :
    25 * c6_f1 p q =
      (-1871424) * ((5 * p + (-3) * q) * (5 * p + (-3) * q)) +
      (-10489824) * ((5 * p + (-3) * q) * (0 * p + 1 * q)) +
      (-75456) * ((0 * p + 1 * q) * (0 * p + 1 * q)) := by
  rw [bernstein_quad_expand (-1871424) (-10489824) (-75456) 5 (-3) 0 1 p q]
  simp only [c6_f1, Int.mul_add, Int.mul_assoc]
  omega

theorem c6_f2_bernstein (p q : Int) :
    484 * c6_f2 p q =
      (-460288) * ((9 * p + (-1) * q) * (9 * p + (-1) * q)) +
      (-15195168) * ((9 * p + (-1) * q) * ((-5) * p + 3 * q)) +
      (-14591520) * (((-5) * p + 3 * q) * ((-5) * p + 3 * q)) := by
  rw [bernstein_quad_expand (-460288) (-15195168) (-14591520) 9 (-1) (-5) 3 p q]
  simp only [c6_f2, Int.mul_add, Int.mul_assoc]
  omega

theorem c6_continuous_one_pole_impossible_all_pq (p q : Int)
    (hq : 0 < q) (hlo : q ≤ 9 * p) (hhi : p ≤ q) :
    (c6_r1 p q * c6_r3 p q - c6_r2 p q * c6_r2 p q < 0) ∨
    (c6_r2 p q * c6_r4 p q - c6_r3 p q * c6_r3 p q < 0) := by
  rw [c6_minor1_eq_f1, c6_minor2_eq_f2]
  by_cases hsplit : 3 * q ≤ 5 * p
  · left
    have hu : 0 ≤ 5 * p + (-3) * q := by omega
    have huq : 0 ≤ (5 * p + (-3) * q) * (0 * p + 1 * q) := Int.mul_nonneg hu (by omega)
    have husq : 0 ≤ (5 * p + (-3) * q) * (5 * p + (-3) * q) := mul_sq_nonneg _
    have hq1 : 1 ≤ 0 * p + 1 * q := by omega
    have hqsq : 1 ≤ (0 * p + 1 * q) * (0 * p + 1 * q) := one_le_sq_of_one_le hq1
    have hb := c6_f1_bernstein p q
    omega
  · right
    have ht1 : 0 ≤ 9 * p + (-1) * q := by omega
    have ht2 : 0 ≤ (-5) * p + 3 * q := by omega
    have ht12 : 0 ≤ (9 * p + (-1) * q) * ((-5) * p + 3 * q) := Int.mul_nonneg ht1 ht2
    have hsq1 : 0 ≤ (9 * p + (-1) * q) * (9 * p + (-1) * q) := mul_sq_nonneg _
    have hsq2 : 0 ≤ ((-5) * p + 3 * q) * ((-5) * p + 3 * q) := mul_sq_nonneg _
    have hb := c6_f2_bernstein p q
    have hsum : 1 ≤ 5 * (9 * p + (-1) * q) + 9 * ((-5) * p + 3 * q) := by omega
    by_cases ht1pos : 1 ≤ 9 * p + (-1) * q
    · have ht1sq : 1 ≤ (9 * p + (-1) * q) * (9 * p + (-1) * q) := one_le_sq_of_one_le ht1pos
      omega
    · have ht2pos : 1 ≤ (-5) * p + 3 * q := by omega
      have ht2sq : 1 ≤ ((-5) * p + 3 * q) * ((-5) * p + 3 * q) := one_le_sq_of_one_le ht2pos
      omega

#print axioms gap_root_exact_sos_identity
#print axioms gap_root_nonneg_on_Ka
#print axioms cauchy_schwarz_moments_universal
#print axioms mixed_cone_all_three_bounds_universal
#print axioms annihilated_cauchy_and_hausdorff_universal
#print axioms gaussian_counterexample_decide
#print axioms c6_continuous_one_pole_impossible_all_pq

end CosmogenesisMixedCone

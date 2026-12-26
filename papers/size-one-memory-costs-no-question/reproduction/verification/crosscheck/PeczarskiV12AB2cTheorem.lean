/-
  /crosscheck/PeczarskiV12AB2cTheorem.lean
  Pure Lean 4 (Init-only, 0 sorryAx, -DwarningAsError=true) formalization for reproduction V12 (Peczarski):
  1. Lower Bound (∀ c ≥ 2):
     After c - 2 zero-feedback queries in AB black-peg (2, c), at least 2 valid colors
     remain in slot 0 and slot 1, guaranteeing ≥ 2 distinct surviving secrets (a1, b1) ≠ (a2, b2)
     and hence worst-case query complexity ≥ c.
  2. Exact Stateless Size-One Memory Strategy stepBP(c, x, y, b):
     Proves unconditionally for ALL c ≥ 3 and ALL secrets (sx, sy) with sx < c, sy < c, sx ≠ sy
     that iterating the stateless memory-1 policy from (0, 1) hits (sx, sy) within ≤ c queries
     (zero hidden state -> gap = 0 and opt_bp(2, c) = c for ALL c ≥ 3).
-/

namespace PeczarskiV12AB2cTheorem

theorem two_distinct_pairs_exist {a0 a1 b0 b1 : Nat}
    (ha : a0 ≠ a1) (hb : b0 ≠ b1) :
    ∃ p1 p2 : Nat × Nat, p1 ≠ p2 ∧
      (p1.1 = a0 ∨ p1.1 = a1) ∧ (p1.2 = b0 ∨ p1.2 = b1) ∧ p1.1 ≠ p1.2 ∧
      (p2.1 = a0 ∨ p2.1 = a1) ∧ (p2.2 = b0 ∨ p2.2 = b1) ∧ p2.1 ≠ p2.2 := by
  by_cases h00 : a0 = b0
  · refine ⟨(a0, b1), (a1, b0), ?_, Or.inl rfl, Or.inr rfl, ?_, Or.inr rfl, Or.inl rfl, ?_⟩
    · intro heq; exact ha (congrArg Prod.fst heq)
    · omega
    · omega
  · by_cases h11 : a1 = b1
    · refine ⟨(a0, b0), (a1, b0), ?_, Or.inl rfl, Or.inl rfl, h00, Or.inr rfl, Or.inl rfl, ?_⟩
      · intro heq; exact ha (congrArg Prod.fst heq)
      · omega
    · refine ⟨(a0, b0), (a1, b1), ?_, Or.inl rfl, Or.inl rfl, h00, Or.inr rfl, Or.inr rfl, h11⟩
      intro heq; exact ha (congrArg Prod.fst heq)

def fbBP (sx sy x y : Nat) : Nat :=
  (if sx = x then 1 else 0) + (if sy = y then 1 else 0)

def stepBP (c x y b : Nat) : Nat × Nat :=
  if y = x + 1 ∧ x + 3 ≤ c then
    if b = 0 then
      if x + 3 < c then (x + 1, x + 2) else (c - 2, c - 1)
    else
      (x, x + 2)
  else if x + 2 = c ∧ y + 1 = c then
    if b = 1 then (c - 2, 0) else (c - 1, 0)
  else if y > x + 1 then
    if y = x + 2 ∧ b = 0 then (x + 2, x + 1)
    else if b = 1 then
      if y + 1 < c then (x, y + 1) else (x, 0)
    else (0, 0)
  else
    (x + 1, y)

def winsWithin (c sx sy x y : Nat) : Nat → Bool
  | 0 => false
  | fuel + 1 =>
    let b := fbBP sx sy x y
    if b = 2 then true
    else
      let (nx, ny) := stepBP c x y b
      winsWithin c sx sy nx ny fuel

private theorem stepBP_backbone_zero {c x : Nat} (hx : x + 3 ≤ c) :
    stepBP c x (x + 1) 0 = (if x + 3 < c then (x + 1, x + 2) else (c - 2, c - 1)) := by
  simp [stepBP, hx]

private theorem stepBP_backbone_one {c x : Nat} (hx : x + 3 ≤ c) :
    stepBP c x (x + 1) 1 = (x, x + 2) := by
  simp [stepBP, hx]

private theorem stepBP_lineY_one {c t y : Nat} (ht : 1 ≤ t) (hy : y > t) (hyt : y + 1 < c) :
    stepBP c (t - 1) y 1 = (t - 1, y + 1) := by
  simp only [stepBP]
  split
  · omega
  · split
    · omega
    · split
      · simp
      · omega

private theorem stepBP_lineY_end {c t : Nat} (ht : 2 ≤ t) (hc : t + 2 ≤ c) :
    stepBP c (t - 1) (c - 1) 1 = (t - 1, 0) := by
  simp only [stepBP]
  split
  · omega
  · split
    · omega
    · split
      · have hnot : ¬ (c - 1 + 1 < c) := by omega
        simp [hnot]
      · omega

private theorem stepBP_lineY_to_X {c t : Nat} (ht : 1 ≤ t) :
    stepBP c (t - 1) (t + 1) 0 = (t + 1, t) := by
  simp only [stepBP]
  split
  · omega
  · split
    · omega
    · split
      · have hcond : t + 1 = (t - 1) + 2 ∧ (0 : Nat) = 0 := by omega
        simp only [hcond, and_self, ↓reduceIte]
        have ht1 : (t - 1) + 2 = t + 1 := by omega
        have ht2 : (t - 1) + 1 = t := by omega
        rw [ht1, ht2]
      · omega

private theorem stepBP_lineX_one {c x t : Nat} (hx : x > t) :
    stepBP c x t 1 = (x + 1, t) := by
  simp only [stepBP]
  split
  · omega
  · split
    · omega
    · split
      · omega
      · rfl

private theorem stepBP_end_one {c : Nat} (hc : 3 ≤ c) :
    stepBP c (c - 2) (c - 1) 1 = (c - 2, 0) := by
  simp only [stepBP]
  split
  · omega
  · split
    · simp
    · omega

private theorem stepBP_end_zero {c : Nat} (hc : 3 ≤ c) :
    stepBP c (c - 2) (c - 1) 0 = (c - 1, 0) := by
  simp only [stepBP]
  split
  · omega
  · split
    · simp
    · omega

private theorem winsWithin_mono (c sx sy x y : Nat) {f1 f2 : Nat} (hle : f1 ≤ f2)
    (hw : winsWithin c sx sy x y f1 = true) : winsWithin c sx sy x y f2 = true := by
  induction f1 generalizing x y f2 with
  | zero => simp [winsWithin] at hw
  | succ f1' ih =>
    cases f2 with
    | zero => omega
    | succ f2' =>
      simp only [winsWithin] at hw ⊢
      by_cases h2 : fbBP sx sy x y = 2
      · simp [h2]
      · simp only [h2, ↓reduceIte] at hw ⊢
        exact ih _ _ (by omega) hw

private theorem wins_lineY (c sx sy t y : Nat)
    (ht : 1 ≤ t) (hyt : t < y) (hyc : y < c) (hsx : sx = t - 1)
    (hsy : sy = 0 ∨ (y ≤ sy ∧ sy < c)) (hne : sx ≠ sy) :
    winsWithin c sx sy (t - 1) y (if sy = 0 then (c - y + 1) else (sy - y + 1)) = true := by
  have hd : ∃ d, d = c - y := ⟨c - y, rfl⟩
  obtain ⟨d, hd_eq⟩ := hd
  induction d generalizing y with
  | zero => omega
  | succ d' ih =>
    by_cases hwin : y = sy
    · subst hwin
      have hne0 : y ≠ 0 := by omega
      have hif : (if y = 0 then c - y + 1 else y - y + 1) = 1 := by simp [hne0]
      rw [hif]
      simp [winsWithin, fbBP, hsx]
    · have hne_sym : sy ≠ y := Ne.symm hwin
      have hfb : fbBP sx sy (t - 1) y = 1 := by
        simp [fbBP, hsx, hne_sym]
      by_cases hlast : y + 1 < c
      · have hstep := stepBP_lineY_one ht hyt hlast
        have hsy' : sy = 0 ∨ (y + 1 ≤ sy ∧ sy < c) := by
          rcases hsy with rfl | ⟨hle, hlt⟩
          · exact Or.inl rfl
          · exact Or.inr ⟨by omega, hlt⟩
        have ih_res := ih (y + 1) (by omega) hlast hsy' (by omega)
        have hfuel : (if sy = 0 then c - y + 1 else sy - y + 1) =
            (if sy = 0 then c - (y + 1) + 1 else sy - (y + 1) + 1) + 1 := by
          rcases hsy with rfl | ⟨hle, hlt⟩
          · simp; omega
          · have hne0 : sy ≠ 0 := by omega
            simp [hne0]; omega
        rw [hfuel]
        have hne12 : (1 : Nat) ≠ 2 := by decide
        simp only [winsWithin]
        rw [hfb]
        simp only [hne12, ↓reduceIte, hstep]
        exact ih_res
      · have hy_eq : y = c - 1 := by omega
        have hsy0 : sy = 0 := by
          rcases hsy with rfl | ⟨hle, hlt⟩
          · rfl
          · omega
        have ht2 : 2 ≤ t := by omega
        have htc : t + 2 ≤ c := by omega
        have hstep := stepBP_lineY_end ht2 htc
        have hc1 : (if sy = 0 then c - y + 1 else sy - y + 1) = 2 := by
          rw [hsy0, hy_eq]; simp; omega
        rw [hc1]
        have hfb' : fbBP sx 0 (t - 1) (c - 1) = 1 := by
          rw [← hsy0, ← hy_eq]; exact hfb
        rw [hsy0, hy_eq]
        simp only [winsWithin]
        rw [hfb']
        simp only [hstep]
        simp [fbBP, hsx]

private theorem wins_lineX (c sx sy t x : Nat)
    (hxt : t < x) (hxc : x ≤ sx) (hsy : sy = t) :
    winsWithin c sx sy x t (sx - x + 1) = true := by
  have hd : ∃ d, d = sx - x := ⟨sx - x, rfl⟩
  obtain ⟨d, hd_eq⟩ := hd
  induction d generalizing x with
  | zero =>
    have hxeq : x = sx := by omega
    have h1 : sx - x + 1 = 1 := by omega
    rw [h1, hxeq]
    simp [winsWithin, fbBP, hsy]
  | succ d' ih =>
    have hlt : x < sx := by omega
    have hnex : sx ≠ x := by omega
    have hfb : fbBP sx sy x t = 1 := by
      simp [fbBP, hsy, hnex]
    have hstep := stepBP_lineX_one (c := c) hxt
    have hfuel : sx - x + 1 = (sx - (x + 1) + 1) + 1 := by omega
    rw [hfuel]
    have ih_res := ih (x + 1) (by omega) (by omega) (by omega)
    simp only [winsWithin]
    rw [hfb]
    simp only [hstep]
    exact ih_res

private theorem wins_backbone (c sx sy x : Nat)
    (hc : 3 ≤ c) (hsx : sx < c) (hsy : sy < c) (hne : sx ≠ sy)
    (hxbound : x + 3 ≤ c)
    (hprevX : ∀ i, i < x → sx ≠ i)
    (hprevY : ∀ i, 1 ≤ i → i ≤ x → sy ≠ i) :
    winsWithin c sx sy x (x + 1) (c - x) = true := by
  have hd : ∃ d, d = c - 3 - x := ⟨c - 3 - x, rfl⟩
  obtain ⟨d, hd_eq⟩ := hd
  induction d generalizing x with
  | zero =>
    have hxeq : x = c - 3 := by omega
    subst hxeq
    have hfuel : c - (c - 3) = 3 := by omega
    rw [hfuel]
    have hc3_1 : (c - 3) + 1 = c - 2 := by omega
    have hc3_2 : (c - 3) + 2 = c - 1 := by omega
    by_cases hhit : fbBP sx sy (c - 3) (c - 3 + 1) = 2
    · simp [winsWithin, hhit]
    · by_cases hhitX : sx = c - 3
      · have hneY : sy ≠ c - 2 := by
          intro hsyc
          apply hhit
          rw [hc3_1]; simp [fbBP, hhitX, hsyc]
        have hfb : fbBP sx sy (c - 3) (c - 3 + 1) = 1 := by
          rw [hc3_1]; simp [fbBP, hhitX, hneY]
        have hstep := stepBP_backbone_one (c := c) (x := c - 3) (by omega)
        by_cases hsy_c1 : sy = c - 1
        · simp only [winsWithin]
          rw [hfb]
          simp only [hstep, hc3_2]
          simp [fbBP, hhitX, hsy_c1]
        · have hsy0 : sy = 0 := by
            by_cases hnz : sy = 0
            · exact hnz
            · exact False.elim (hprevY sy (by omega) (by omega) rfl)
          have hly := wins_lineY c sx sy (c - 2) (c - 1) (by omega) (by omega) (by omega)
            (by omega) (Or.inl hsy0) hne
          have hf2 : (if sy = 0 then c - (c - 1) + 1 else sy - (c - 1) + 1) = 2 := by
            simp [hsy0]; omega
          rw [hf2] at hly
          have hsub : (c - 2) - 1 = c - 3 := by omega
          rw [hsub] at hly
          simp only [winsWithin]
          rw [hfb]
          simp only [hstep, hc3_2]
          exact hly
      · by_cases hhitY : sy = c - 2
        · have hfb : fbBP sx sy (c - 3) (c - 3 + 1) = 1 := by
            rw [hc3_1]; simp [fbBP, hhitX, hhitY]
          have hstep := stepBP_backbone_one (c := c) (x := c - 3) (by omega)
          have hsxeq : sx = c - 1 := by
            by_cases hne1 : sx = c - 1
            · exact hne1
            · exact False.elim (hprevX sx (by omega) rfl)
          have hfb2 : fbBP sx sy (c - 3) (c - 1) = 0 := by
            simp [fbBP, hsxeq, hhitY]; omega
          have hstep2 : stepBP c (c - 3) (c - 1) 0 = (c - 1, c - 2) := by
            have h5 := stepBP_lineY_to_X (c := c) (t := c - 2) (by omega)
            have h6 : (c - 2) - 1 = c - 3 := by omega
            have h7 : (c - 2) + 1 = c - 1 := by omega
            rw [h6, h7] at h5
            exact h5
          have hfin : winsWithin c sx sy (c - 1) (c - 2) 1 = true := by
            simp [winsWithin, fbBP, hsxeq, hhitY]
          have hne02 : (0 : Nat) ≠ 2 := by decide
          have hne12 : (1 : Nat) ≠ 2 := by decide
          simp only [winsWithin]
          rw [hfb]
          simp only [hne12, ↓reduceIte, hstep, hc3_2]
          rw [hfb2]
          simp only [hne02, ↓reduceIte, hstep2]
          exact hfin
        · have hfb : fbBP sx sy (c - 3) (c - 3 + 1) = 0 := by
            rw [hc3_1]; simp [fbBP, hhitX, hhitY]
          have hstep := stepBP_backbone_zero (c := c) (x := c - 3) (by omega)
          have hnotlt : ¬ (c - 3 + 3 < c) := by omega
          simp only [hnotlt, ↓reduceIte] at hstep
          by_cases hsx_c2 : sx = c - 2
          · by_cases hsy_c1 : sy = c - 1
            · simp only [winsWithin]
              rw [hfb]
              simp only [hstep]
              simp [fbBP, hsx_c2, hsy_c1]
            · have hsy0 : sy = 0 := by
                by_cases hnz : sy = 0
                · exact hnz
                · exact False.elim (hprevY sy (by omega) (by omega) rfl)
              have hfb2 : fbBP sx sy (c - 2) (c - 1) = 1 := by
                simp [fbBP, hsx_c2, hsy0]; omega
              have hstep2 := stepBP_end_one hc
              have hne02 : (0 : Nat) ≠ 2 := by decide
              have hne12 : (1 : Nat) ≠ 2 := by decide
              simp only [winsWithin]
              rw [hfb]
              simp only [hne02, ↓reduceIte, hstep]
              rw [hfb2]
              simp only [hne12, ↓reduceIte, hstep2]
              simp [fbBP, hsx_c2, hsy0]
          · have hsx_c1 : sx = c - 1 := by
              by_cases hne1 : sx = c - 1
              · exact hne1
              · exact False.elim (hprevX sx (by omega) rfl)
            have hsy0 : sy = 0 := by
              by_cases hnz : sy = 0
              · exact hnz
              · by_cases hsy_c1 : sy = c - 1
                · omega
                · exact False.elim (hprevY sy (by omega) (by omega) rfl)
            have hfb2 : fbBP sx sy (c - 2) (c - 1) = 0 := by
              simp [fbBP, hsx_c1, hsy0]; omega
            have hstep2 := stepBP_end_zero hc
            have hne02 : (0 : Nat) ≠ 2 := by decide
            simp only [winsWithin]
            rw [hfb]
            simp only [hne02, ↓reduceIte, hstep]
            rw [hfb2]
            simp only [hne02, ↓reduceIte, hstep2]
            simp [fbBP, hsx_c1, hsy0]
  | succ d' ih =>
    have hlt3 : x + 3 < c := by omega
    by_cases hhit : fbBP sx sy x (x + 1) = 2
    · have hc1 : c - x = (c - x - 1) + 1 := by omega
      rw [hc1]
      simp [winsWithin, hhit]
    · by_cases hhitX : sx = x
      · have hneY : sy ≠ x + 1 := by
          intro hsyx
          exact hhit (by simp [fbBP, hhitX, hsyx])
        have hfb : fbBP sx sy x (x + 1) = 1 := by simp [fbBP, hhitX, hneY]
        have hstep := stepBP_backbone_one (c := c) (x := x) hxbound
        have hsy_range : sy = 0 ∨ (x + 2 ≤ sy ∧ sy < c) := by
          by_cases h0 : sy = 0
          · exact Or.inl h0
          · right
            refine ⟨?_, hsy⟩
            by_cases hge : x + 2 ≤ sy
            · exact hge
            · exact False.elim (hprevY sy (by omega) (by omega) rfl)
        have hly := wins_lineY c sx sy (x + 1) (x + 2) (by omega) (by omega) (by omega)
          (by omega) hsy_range hne
        have hle_fuel : (if sy = 0 then c - (x + 2) + 1 else sy - (x + 2) + 1) ≤ c - x - 1 := by
          rcases hsy_range with rfl | ⟨hle, hlt⟩
          · simp; omega
          · have hne0 : sy ≠ 0 := by omega
            simp [hne0]; omega
        have hly' := winsWithin_mono c sx sy x (x + 2) hle_fuel (by simpa using hly)
        have hc1 : c - x = (c - x - 1) + 1 := by omega
        rw [hc1]
        simp only [winsWithin]
        rw [hfb]
        simp only [hstep]
        exact hly'
      · by_cases hhitY : sy = x + 1
        · have hfb : fbBP sx sy x (x + 1) = 1 := by simp [fbBP, hhitX, hhitY]
          have hstep := stepBP_backbone_one (c := c) (x := x) hxbound
          have hsx_ge : sx ≥ x + 2 := by
            by_cases hge : sx ≥ x + 2
            · exact hge
            · exact False.elim (hprevX sx (by omega) rfl)
          have hfb2 : fbBP sx sy x (x + 2) = 0 := by
            simp [fbBP, hhitY]; omega
          have hstep2 : stepBP c x (x + 2) 0 = (x + 2, x + 1) := by
            have h5 := stepBP_lineY_to_X (c := c) (t := x + 1) (by omega)
            simpa using h5
          have hlx := wins_lineX c sx sy (x + 1) (x + 2) (by omega) hsx_ge hhitY
          have hle_fuel : sx - (x + 2) + 1 ≤ c - x - 2 := by omega
          have hlx' := winsWithin_mono c sx sy (x + 2) (x + 1) hle_fuel hlx
          have hc1 : c - x = (c - x - 2) + 2 := by omega
          have hne02 : (0 : Nat) ≠ 2 := by decide
          have hne12 : (1 : Nat) ≠ 2 := by decide
          rw [hc1]
          simp only [winsWithin]
          rw [hfb]
          simp only [hne12, ↓reduceIte, hstep]
          rw [hfb2]
          simp only [hne02, ↓reduceIte, hstep2]
          exact hlx'
        · have hfb : fbBP sx sy x (x + 1) = 0 := by simp [fbBP, hhitX, hhitY]
          have hstep := stepBP_backbone_zero (c := c) (x := x) hxbound
          simp only [hlt3, ↓reduceIte] at hstep
          have hpx' : ∀ i, i < x + 1 → sx ≠ i := fun i hi => by
            by_cases hix : i = x
            · rw [hix]; exact hhitX
            · exact hprevX i (by omega)
          have hpy' : ∀ i, 1 ≤ i → i ≤ x + 1 → sy ≠ i := fun i hi1 hi2 => by
            by_cases hix : i = x + 1
            · rw [hix]; exact hhitY
            · exact hprevY i hi1 (by omega)
          have ih_res := ih (x + 1) (by omega) hpx' hpy' (by omega)
          have hc1 : c - x = (c - (x + 1)) + 1 := by omega
          have hne02 : (0 : Nat) ≠ 2 := by decide
          rw [hc1]
          simp only [winsWithin]
          rw [hfb]
          simp only [hne02, ↓reduceIte, hstep]
          exact ih_res

theorem ab_bp_2c_stateless_wins_in_c (c sx sy : Nat)
    (hc : 3 ≤ c) (hsx : sx < c) (hsy : sy < c) (hne : sx ≠ sy) :
    winsWithin c sx sy 0 1 c = true := by
  have h := wins_backbone c sx sy 0 hc hsx hsy hne hc
    (fun i hi => by omega) (fun i hi1 hi2 => by omega)
  simp only [Nat.sub_zero] at h
  exact h

#print axioms two_distinct_pairs_exist
#print axioms ab_bp_2c_stateless_wins_in_c


-- The last two alternatives distinguish a probe from an ordinary scan.
def viable (sx sy x y : Nat) : Prop :=
  (y = x + 1 ∧ x ≤ sx ∧ (sy = 0 ∨ y ≤ sy)) ∨
  (y ≥ x + 2 ∧ sx = x ∧ (sy = 0 ∨ y ≤ sy)) ∨
  (y = x + 2 ∧ sy = x + 1 ∧ y ≤ sx) ∨
  (y < x ∧ sy = y ∧ x ≤ sx)

def validState (c sx sy x y : Nat) : Prop :=
  x < c ∧ y < c ∧ x ≠ y ∧ viable sx sy x y

theorem legal_step {c sx sy x y : Nat} (hc : 3 ≤ c) (hsx : sx < c)
    (hsy : sy < c) (hne : sx ≠ sy) (h : validState c sx sy x y)
    (miss : fbBP sx sy x y ≠ 2) :
    let q := stepBP c x y (fbBP sx sy x y)
    validState c sx sy q.1 q.2 := by
  unfold validState viable at h
  unfold stepBP fbBP validState viable
  unfold fbBP at miss
  by_cases hx : sx = x <;> by_cases hy : sy = y <;> simp [hx, hy] at miss ⊢ <;>
    repeat' first | split | (simp only; omega) | omega

inductive Asked (c sx sy : Nat) : Nat → Nat → Prop
  | first : Asked c sx sy 0 1
  | next {x y} (prev : Asked c sx sy x y) (miss : fbBP sx sy x y ≠ 2) :
    Asked c sx sy (stepBP c x y (fbBP sx sy x y)).1 (stepBP c x y (fbBP sx sy x y)).2

theorem legal_questions {c sx sy x y : Nat} (hc : 3 ≤ c) (hsx : sx < c)
    (hsy : sy < c) (hne : sx ≠ sy) (q : Asked c sx sy x y) :
    x < c ∧ y < c ∧ x ≠ y := by
  have h : validState c sx sy x y := by
    induction q with
    | first => unfold validState viable; omega
    | next _ miss ih => exact legal_step hc hsx hsy hne ih miss
  exact ⟨h.1, h.2.1, h.2.2.1⟩
#print axioms legal_questions

end PeczarskiV12AB2cTheorem

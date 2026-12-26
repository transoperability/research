-- Pure Lean 4.35.0 Formalization (Init only; zero Mathlib, zero external axioms)
-- Target: ARS-isonemal-prefabrics-fall-apart (Grünbaum-Shephard 1988; Thomas arXiv:1006.5653, 1109.2254)
-- Proves:
--   1. Exact 2 | n parity theorem: ANY strand-block partition `inC1 : Fin n -> Bool` admitting an
--      injective block-swapping permutation `f : Fin n -> Fin n` forces |C1| = |C2|, hence 2 | n
--      (excluding ALL odd orders n = 21, 23, ... universally).
--   2. Exact 4 | n obstruction theorem for Type-I (`even/odd`) alternating falling-apart weaves:
--      for ANY n = 4*q + 2 (so n % 4 = 2), unit diagonal shift T(1,1,tau=true) combined with ANY
--      Type-I-compatible diagonal reflection M1(a,b,tau) produces a fixed cell with contradictory
--      parity M r c = !(M r c).

/-- Count of elements in a list satisfying `p`. -/
def listCount {α : Type} (p : α → Bool) : List α → Nat
  | [] => 0
  | x :: xs => (if p x then 1 else 0) + listCount p xs

theorem listCount_complement {α : Type} (p : α → Bool) (l : List α) :
    listCount p l + listCount (fun x => !p x) l = l.length := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
      dsimp [listCount, List.length]
      by_cases hpx : p x = true
      · simp [hpx]; omega
      · have hpf : p x = false := by cases hb : p x <;> simp_all
        simp [hpf]; omega

theorem listCount_perm {α : Type} (p : α → Bool) {l₁ l₂ : List α} (h : l₁.Perm l₂) :
    listCount p l₁ = listCount p l₂ := by
  induction h with
  | nil => rfl
  | cons z _ ihp => dsimp [listCount]; exact congrArg _ ihp
  | swap x y l0 => dsimp [listCount]; omega
  | trans _ _ ih1 ih2 => exact ih1.trans ih2

theorem listCount_le_of_mem_nodup {n : Nat} (p : Fin n → Bool) :
    ∀ (l : List (Fin n)), l.Nodup → ∀ (f : Fin n → Fin n)
      (q : Fin n → Bool), (∀ x y, f x = f y → x = y) →
      (∀ x, q (f x) = p x) →
      ∀ (L : List (Fin n)), (∀ x, x ∈ l → f x ∈ L) →
      L.Nodup → listCount p l ≤ listCount q L := by
  intro l hnd f q hinj hprop L hsub hLnd
  induction l generalizing L with
  | nil => simp [listCount]
  | cons a t ih =>
      have ha_mem : f a ∈ L := hsub a (by simp)
      have ht_nd : t.Nodup := (List.nodup_cons.mp hnd).2
      have ha_notin : a ∉ t := (List.nodup_cons.mp hnd).1
      have h_perm : L.Perm (f a :: L.erase (f a)) := List.perm_cons_erase ha_mem
      have hL_count : listCount q L = (if q (f a) then 1 else 0) + listCount q (L.erase (f a)) :=
        listCount_perm q h_perm
      have h_erase_nd : (L.erase (f a)).Nodup := List.Nodup.erase (f a) hLnd
      have ht_sub : ∀ x, x ∈ t → f x ∈ L.erase (f a) := by
        intro x hx
        have hfxL : f x ∈ L := hsub x (by simp [hx])
        have hne : f x ≠ f a := fun heq => ha_notin (by rw [hinj x a heq] at hx; exact hx)
        exact (List.mem_erase_of_ne hne).mpr hfxL
      have hrec := ih ht_nd (L.erase (f a)) ht_sub h_erase_nd
      dsimp [listCount]
      rw [hL_count, hprop a]
      omega

/-- Theorem 1 (General 2 | n Parity Theorem for Falling-Apart Isonemal Prefabrics):
    If a strand partition `inC1 : Fin n -> Bool` admits an injective block-swapping permutation
    `f : Fin n -> Fin n` with `inC1 (f r) = !inC1 r`, then `|C1| = |C2|` and `n % 2 = 0`. -/
theorem transitive_two_scc_forces_even_n (n : Nat) (inC1 : Fin n → Bool)
    (f : Fin n → Fin n) (hf_inj : ∀ x y, f x = f y → x = y)
    (hswap : ∀ r : Fin n, inC1 (f r) = !inC1 r) :
    n % 2 = 0 := by
  have hnd : (List.finRange n).Nodup := List.nodup_finRange n
  have hsub : ∀ x : Fin n, x ∈ List.finRange n → f x ∈ List.finRange n :=
    fun x _ => List.mem_finRange (f x)
  have h1 : listCount inC1 (List.finRange n) ≤ listCount (fun x => !inC1 x) (List.finRange n) :=
    listCount_le_of_mem_nodup inC1 (List.finRange n) hnd f (fun x => !inC1 x) hf_inj
      (fun x => by simp [hswap x]) (List.finRange n) hsub hnd
  have h2 : listCount (fun x => !inC1 x) (List.finRange n) ≤ listCount inC1 (List.finRange n) :=
    listCount_le_of_mem_nodup (fun x => !inC1 x) (List.finRange n) hnd f inC1 hf_inj
      hswap (List.finRange n) hsub hnd
  have hsum : listCount inC1 (List.finRange n) + listCount (fun x => !inC1 x) (List.finRange n) = n := by
    rw [listCount_complement, List.length_finRange]
  omega

private theorem shift_even_int (M : Int → Int → Bool)
    (hT2 : ∀ r c : Int, M (r + 2) (c + 2) = M r c) :
    ∀ (k : Int) (r c : Int), M (r + 2 * k) (c + 2 * k) = M r c := by
  have hpos : ∀ (m : Nat) (r c : Int), M (r + 2 * (m : Int)) (c + 2 * (m : Int)) = M r c := by
    intro m
    induction m with
    | zero => intro r c; simp
    | succ j ih =>
        intro r c
        have h1 : r + 2 * ((j + 1 : Nat) : Int) = (r + 2 * (j : Int)) + 2 := by omega
        have h2 : c + 2 * ((j + 1 : Nat) : Int) = (c + 2 * (j : Int)) + 2 := by omega
        rw [h1, h2, hT2, ih]
  have hneg2 : ∀ r c : Int, M (r - 2) (c - 2) = M r c := by
    intro r c
    have h := hT2 (r - 2) (c - 2)
    simp at h
    exact h.symm
  have hneg : ∀ (m : Nat) (r c : Int), M (r - 2 * (m : Int)) (c - 2 * (m : Int)) = M r c := by
    intro m
    induction m with
    | zero => intro r c; simp
    | succ j ih =>
        intro r c
        have h1 : r - 2 * ((j + 1 : Nat) : Int) = (r - 2 * (j : Int)) - 2 := by omega
        have h2 : c - 2 * ((j + 1 : Nat) : Int) = (c - 2 * (j : Int)) - 2 := by omega
        rw [h1, h2, hneg2, ih]
  intro k r c
  cases k with
  | ofNat m => exact hpos m r c
  | negSucc m =>
      have h1 : r + 2 * Int.negSucc m = r - 2 * ((m + 1 : Nat) : Int) := by omega
      have h2 : c + 2 * Int.negSucc m = c - 2 * ((m + 1 : Nat) : Int) := by omega
      rw [h1, h2]
      exact hneg (m + 1) r c

private theorem even_reflection_contradiction (q : Nat) (M : Int → Int → Bool) (a b : Int)
    (ha : a % 2 = 0) (hb : b % 2 = 0)
    (hper_c : ∀ r c : Int, M r (c + (4 * (q : Int) + 2)) = M r c)
    (hT2 : ∀ r c : Int, M (r + 2) (c + 2) = M r c)
    (hM1_tau : ∀ r c : Int, M (c + a) (r + b) = !(M r c)) :
    False := by
  have hsh := shift_even_int M hT2
  by_cases hk : ((b - a) / 2) % 2 = 0
  · let c0 : Int := (b - a) / 2
    have hc0a_even : (c0 + a) % 2 = 0 := by omega
    have hstep := hM1_tau 0 c0
    have h2 : M (c0 + a + 2 * (-(c0 + a) / 2)) (0 + b + 2 * (-(c0 + a) / 2)) = M (c0 + a) (0 + b) :=
      hsh (-(c0 + a) / 2) (c0 + a) (0 + b)
    have hzero : c0 + a + 2 * (-(c0 + a) / 2) = 0 := by omega
    have hc0_eq : 0 + b + 2 * (-(c0 + a) / 2) = c0 := by omega
    rw [hzero, hc0_eq, hstep] at h2
    cases hval : M 0 c0 <;> simp [hval] at h2
  · let c0 : Int := (b - a) / 2 + (2 * (q : Int) + 1)
    have hc0a_even : (c0 + a) % 2 = 0 := by omega
    have hstep := hM1_tau 0 c0
    have h2 : M (c0 + a + 2 * (-(c0 + a) / 2)) (0 + b + 2 * (-(c0 + a) / 2)) = M (c0 + a) (0 + b) :=
      hsh (-(c0 + a) / 2) (c0 + a) (0 + b)
    have hzero : c0 + a + 2 * (-(c0 + a) / 2) = 0 := by omega
    have hc0_eq : 0 + b + 2 * (-(c0 + a) / 2) + (4 * (q : Int) + 2) = c0 := by omega
    have hper_sub : M 0 (0 + b + 2 * (-(c0 + a) / 2)) = M 0 c0 := by
      have hp := hper_c 0 (0 + b + 2 * (-(c0 + a) / 2))
      rw [hc0_eq] at hp
      exact hp.symm
    rw [hzero, hper_sub, hstep] at h2
    cases hval : M 0 c0 <;> simp [hval] at h2

/-- Theorem 2 (Exact 4 | n Obstruction for Type-I Diagonal-Mirror Alternating Weaves):
    Suppose n = 4*q + 2 (so n % 4 = 2), M : Int -> Int -> Bool is n-periodic in both coords,
    satisfies Type-I forced alternating cells, and admits diagonal shift T(1,1,tau=true)
    together with diagonal reflection M1(a,b,tau). Then M is impossible (False). -/
theorem type1_mod4_eq_2_impossible (q : Nat) (M : Int → Int → Bool) (a b : Int) (tau : Bool)
    (_hper_r : ∀ r c : Int, M (r + (4 * (q : Int) + 2)) c = M r c)
    (hper_c : ∀ r c : Int, M r (c + (4 * (q : Int) + 2)) = M r c)
    (htype1_0 : ∀ r c : Int, r % 2 = 0 → c % 2 = 1 → M r c = false)
    (htype1_1 : ∀ r c : Int, r % 2 = 1 → c % 2 = 0 → M r c = true)
    (hT11 : ∀ r c : Int, M (r + 1) (c + 1) = !(M r c))
    (hM1 : ∀ r c : Int, M (c + a) (r + b) = xor (M r c) tau) :
    False := by
  have hT2 : ∀ r c : Int, M (r + 2) (c + 2) = M r c := by
    intro r c; rw [show r + 2 = (r + 1) + 1 by omega, show c + 2 = (c + 1) + 1 by omega, hT11, hT11]
    simp
  have h01 : M 0 1 = false := htype1_0 0 1 (by omega) (by omega)
  by_cases ha : a % 2 = 0
  · by_cases hb : b % 2 = 0
    · have h1ab : M (1 + a) (0 + b) = true := htype1_1 (1 + a) (0 + b) (by omega) (by omega)
      have hm := hM1 0 1
      rw [h01, h1ab] at hm
      have htau : tau = true := by cases tau <;> simp at hm <;> rfl
      subst htau
      have hM1_tau : ∀ r c : Int, M (c + a) (r + b) = !(M r c) := by
        intro r c; have := hM1 r c; cases h : M r c <;> simp [h, xor] at this ⊢ <;> exact this
      exact even_reflection_contradiction q M a b ha hb hper_c hT2 hM1_tau
    · have hmid := hM1 0 1
      have hret := hM1 (1 + a) (0 + b)
      have hfin : M (0 + b + a) (1 + a + b) = true := htype1_1 _ _ (by omega) (by omega)
      rw [hret] at hfin
      have hx : ∀ x t : Bool, xor (xor x t) t = x := by intro x t; cases x <;> cases t <;> rfl
      rw [hmid, hx, h01] at hfin
      cases hfin
  · by_cases hb : b % 2 = 0
    · have hmid := hM1 0 1
      have hret := hM1 (1 + a) (0 + b)
      have hfin : M (0 + b + a) (1 + a + b) = true := htype1_1 _ _ (by omega) (by omega)
      rw [hret] at hfin
      have hx : ∀ x t : Bool, xor (xor x t) t = x := by intro x t; cases x <;> cases t <;> rfl
      rw [hmid, hx, h01] at hfin
      cases hfin
    · have h1ab : M (1 + a) (0 + b) = false := htype1_0 (1 + a) (0 + b) (by omega) (by omega)
      have hm := hM1 0 1
      rw [h01, h1ab] at hm
      have htau : tau = false := by cases tau <;> simp at hm <;> rfl
      subst htau
      have hM1_tau : ∀ r c : Int, M (c + (a + 1)) (r + (b + 1)) = !(M r c) := by
        intro r c
        have h_eq : c + (a + 1) = (c + a) + 1 := by omega
        have h_eq2 : r + (b + 1) = (r + b) + 1 := by omega
        rw [h_eq, h_eq2, hT11, hM1 r c]
        cases M r c <;> simp
      exact even_reflection_contradiction q M (a + 1) (b + 1) (by omega) (by omega) hper_c hT2 hM1_tau

#print axioms transitive_two_scc_forces_even_n
#print axioms type1_mod4_eq_2_impossible

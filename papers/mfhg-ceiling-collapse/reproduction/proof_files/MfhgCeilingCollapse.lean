/-
  MfhgCeilingCollapse.lean — Pure Init-only Lean 4 formalization of:
    1. Exact Complement-Involution Bipartition Sum Identity over arbitrary
       linearly ordered abelian groups (OrderedAbGroup α, covering ℤ, ℚ, ℝ):
         ∑_{c ∈ allBools n} margin(N, c) = 2 * ∑_{i < n} sgnZero(S_i) ≤ 2 * n
    2. Universal Grand-Coalition Impossibility for all n ≥ 4 & all W : Nat → Nat → α
    3. Universal |C| ≤ 3 Ceiling Corollary
    4. Symmetric 3-Agent Uniformity Theorem (sym ℝ: w_01 = w_02 = w_12 > 0)
    5. Concrete OrderedAbGroup Int instantiation
  Zero Mathlib imports, zero sorryAx.
-/

namespace MfhgCeiling

/-! ### 1. Abstract Linearly Ordered Abelian Group (covers ℤ, ℚ, ℝ) -/

class OrderedAbGroup (α : Type) where
  zero : α
  add : α → α → α
  neg : α → α
  lt : α → α → Prop
  add_comm : ∀ a b : α, add a b = add b a
  add_assoc : ∀ a b c : α, add (add a b) c = add a (add b c)
  zero_add : ∀ a : α, add zero a = a
  add_left_neg : ∀ a : α, add (neg a) a = zero
  lt_irrefl : ∀ a : α, ¬ lt a a
  lt_trans : ∀ {a b c : α}, lt a b → lt b c → lt a c
  lt_trichotomy : ∀ a b : α, lt a b ∨ a = b ∨ lt b a
  add_lt_add_left : ∀ {b c : α} (a : α), lt b c → lt (add a b) (add a c)

section OAG
variable {α : Type} [G : OrderedAbGroup α]

local infixl:65 " ⊞ " => OrderedAbGroup.add
local prefix:75 "⊝ " => OrderedAbGroup.neg
local notation:65 a " ⊟ " b => OrderedAbGroup.add a (OrderedAbGroup.neg b)
local infix:50 " ≺ " => OrderedAbGroup.lt

theorem add_zero' (a : α) : (a ⊞ G.zero) = a := by
  rw [G.add_comm]; exact G.zero_add a

theorem zero_add' (a : α) : (G.zero ⊞ a) = a := G.zero_add a
theorem add_comm' (a b : α) : (a ⊞ b) = (b ⊞ a) := G.add_comm a b
theorem add_assoc' (a b c : α) : ((a ⊞ b) ⊞ c) = (a ⊞ (b ⊞ c)) := G.add_assoc a b c
theorem add_left_neg' (a : α) : ((⊝ a) ⊞ a) = G.zero := G.add_left_neg a

theorem add_right_neg' (a : α) : (a ⊞ (⊝ a)) = G.zero := by
  rw [add_comm']; exact add_left_neg' a

theorem neg_zero_eq : (⊝ (G.zero : α)) = G.zero := by
  have h : ((⊝ (G.zero : α)) ⊞ G.zero) = G.zero := add_left_neg' G.zero
  rw [add_zero'] at h; exact h

theorem add_lt_add_right {a b : α} (c : α) (h : a ≺ b) : (a ⊞ c) ≺ (b ⊞ c) := by
  rw [G.add_comm a c, G.add_comm b c]
  exact G.add_lt_add_left c h

theorem neg_lt_neg {a b : α} (h : a ≺ b) : (⊝ b) ≺ (⊝ a) := by
  have h1 : (((⊝ a) ⊞ a) ⊞ (⊝ b)) ≺ (((⊝ a) ⊞ b) ⊞ (⊝ b)) :=
    add_lt_add_right (⊝ b) (G.add_lt_add_left (⊝ a) h)
  rw [add_left_neg', zero_add'] at h1
  rw [add_assoc', add_right_neg', add_zero'] at h1
  exact h1

theorem lt_zero_iff_zero_lt_neg (a : α) : (a ≺ G.zero) ↔ (G.zero ≺ (⊝ a)) := by
  constructor
  · intro h
    have h1 := add_lt_add_right (⊝ a) h
    rw [add_right_neg', zero_add'] at h1; exact h1
  · intro h
    have h1 := G.add_lt_add_left a h
    rw [add_zero', add_right_neg'] at h1; exact h1

theorem lt_asymm {a b : α} (h1 : a ≺ b) (h2 : b ≺ a) : False :=
  G.lt_irrefl a (G.lt_trans h1 h2)

theorem eq_neg_of_add_eq_zero {a b : α} (h : (a ⊞ b) = G.zero) : a = (⊝ b) := by
  calc a = (a ⊞ G.zero) := (add_zero' a).symm
    _ = (a ⊞ (b ⊞ (⊝ b))) := by rw [add_right_neg']
    _ = ((a ⊞ b) ⊞ (⊝ b)) := (add_assoc' a b (⊝ b)).symm
    _ = (G.zero ⊞ (⊝ b)) := by rw [h]
    _ = (⊝ b) := zero_add' (⊝ b)

theorem neg_add' (a b : α) : (⊝ (a ⊞ b)) = ((⊝ a) ⊞ (⊝ b)) := by
  symm
  apply eq_neg_of_add_eq_zero
  calc (((⊝ a) ⊞ (⊝ b)) ⊞ (a ⊞ b))
      = (((⊝ a) ⊞ a) ⊞ ((⊝ b) ⊞ b)) := by
          rw [add_assoc', add_assoc']
          congr 1
          rw [← add_assoc' (⊝ b), add_comm' (⊝ b) a, add_assoc']
    _ = (G.zero ⊞ G.zero) := by rw [add_left_neg', add_left_neg']
    _ = G.zero := add_zero' G.zero

noncomputable def sgnZero (x : α) : Int :=
  @ite Int (G.lt G.zero x) (Classical.propDecidable _) 1
    (@ite Int (G.lt x G.zero) (Classical.propDecidable _) (-1) 0)

theorem my_if_pos {β : Type} {c : Prop} [Decidable c] (h : c) (a b : β) :
    (if c then a else b) = a := by
  split
  · rfl
  · contradiction

theorem my_if_neg {β : Type} {c : Prop} [Decidable c] (h : ¬ c) (a b : β) :
    (if c then a else b) = b := by
  split
  · contradiction
  · rfl

theorem sgnZero_pos {x : α} (h : G.lt G.zero x) : sgnZero x = 1 := by
  unfold sgnZero
  exact @my_if_pos Int _ (Classical.propDecidable _) h 1 _

theorem sgnZero_neg_lt {x : α} (h : G.lt x G.zero) : sgnZero x = -1 := by
  unfold sgnZero
  have hnot : ¬ G.lt G.zero x := fun hp => lt_asymm hp h
  rw [@my_if_neg Int _ (Classical.propDecidable _) hnot 1 _]
  exact @my_if_pos Int _ (Classical.propDecidable _) h (-1) 0

theorem sgnZero_zero : sgnZero (G.zero : α) = 0 := by
  unfold sgnZero
  have hirr : ¬ G.lt G.zero G.zero := G.lt_irrefl G.zero
  rw [@my_if_neg Int _ (Classical.propDecidable _) hirr 1 _]
  exact @my_if_neg Int _ (Classical.propDecidable _) hirr (-1) 0

theorem sgnZero_neg (x : α) : sgnZero (⊝ x) = - sgnZero x := by
  rcases G.lt_trichotomy G.zero x with hpos | heq | hneg
  · have hnx : G.lt (⊝ x) G.zero := by
      have := neg_lt_neg hpos
      rw [neg_zero_eq] at this; exact this
    rw [sgnZero_pos hpos, sgnZero_neg_lt hnx]
  · rw [← heq, neg_zero_eq, sgnZero_zero]; decide
  · have hp : G.lt G.zero (⊝ x) := (lt_zero_iff_zero_lt_neg x).mp hneg
    rw [sgnZero_neg_lt hneg, sgnZero_pos hp]; decide

theorem sgnZero_add_zero {x y : α} (h : (x ⊞ y) = G.zero) :
    sgnZero x + sgnZero y = 0 := by
  have hx : x = (⊝ y) := eq_neg_of_add_eq_zero h
  rw [hx, sgnZero_neg]; omega

theorem sgnZero_le_one (x : α) : sgnZero x ≤ 1 := by
  rcases G.lt_trichotomy G.zero x with hpos | heq | hneg
  · rw [sgnZero_pos hpos]; omega
  · rw [← heq, sgnZero_zero]; omega
  · rw [sgnZero_neg_lt hneg]; omega

def onsmul : Nat → α → α
  | 0, _ => G.zero
  | k + 1, x => onsmul k x ⊞ x

theorem onsmul_zero_arg : ∀ k : Nat, onsmul k (G.zero : α) = G.zero
  | 0 => rfl
  | k + 1 => by simp [onsmul, onsmul_zero_arg k, add_zero']

theorem onsmul_add (x y : α) : ∀ k : Nat, onsmul k (x ⊞ y) = onsmul k x ⊞ onsmul k y
  | 0 => by simp [onsmul, zero_add']
  | m + 1 => by
      simp only [onsmul, onsmul_add x y m]
      rw [add_assoc', add_assoc']
      congr 1
      rw [← add_assoc' (onsmul m y), add_comm' (onsmul m y) x, add_assoc']

theorem onsmul_neg (x : α) : ∀ k : Nat, onsmul k (⊝ x) = (⊝ onsmul k x)
  | 0 => by simp [onsmul, neg_zero_eq]
  | m + 1 => by simp [onsmul, onsmul_neg x m, neg_add']

theorem onsmul_pos {x : α} (hx : G.zero ≺ x) : ∀ k : Nat, G.zero ≺ onsmul (k + 1) x
  | 0 => by simp [onsmul, zero_add']; exact hx
  | k + 1 => by
      have ih := onsmul_pos hx k
      change G.zero ≺ (onsmul (k + 1) x ⊞ x)
      have h1 : (G.zero ⊞ x) ≺ (onsmul (k + 1) x ⊞ x) := add_lt_add_right x ih
      rw [zero_add'] at h1
      exact G.lt_trans hx h1

theorem onsmul_lt_onsmul_iff (k : Nat) (x y : α) :
    (onsmul (k + 1) x ≺ onsmul (k + 1) y) ↔ (x ≺ y) := by
  have hsub : ∀ a b : α, G.lt a b ↔ G.lt G.zero (b ⊟ a) := by
    intro a b
    constructor
    · intro hab
      have := add_lt_add_right (⊝ a) hab
      rw [add_right_neg'] at this; exact this
    · intro hpos
      have := add_lt_add_right a hpos
      rw [zero_add', add_assoc', add_left_neg', add_zero'] at this
      exact this
  have hd : (onsmul (k + 1) y ⊟ onsmul (k + 1) x) = onsmul (k + 1) (y ⊟ x) := by
    rw [← onsmul_neg x (k + 1), ← onsmul_add y (⊝ x) (k + 1)]
  rw [hsub (onsmul (k + 1) x) (onsmul (k + 1) y), hd, hsub x y]
  constructor
  · intro hp
    rcases G.lt_trichotomy G.zero (y ⊟ x) with h | h | h
    · exact h
    · exfalso
      have hz : (y ⊟ x) = G.zero := h.symm
      rw [hz, onsmul_zero_arg] at hp
      exact G.lt_irrefl G.zero hp
    · exfalso
      have hn : G.lt G.zero (⊝ (y ⊟ x)) := (lt_zero_iff_zero_lt_neg _).mp h
      have hnp := onsmul_pos hn k
      rw [onsmul_neg] at hnp
      have hnp' : G.lt (onsmul (k + 1) (y ⊟ x)) G.zero := (lt_zero_iff_zero_lt_neg _).mpr hnp
      exact lt_asymm hp hnp'
  · intro hx
    exact onsmul_pos hx k

theorem sgnZero_onsmul (k : Nat) (x : α) :
    sgnZero (onsmul (k + 1) x) = sgnZero x := by
  have h1 : (G.zero ≺ onsmul (k + 1) x) ↔ (G.zero ≺ x) := by
    have := onsmul_lt_onsmul_iff k G.zero x
    rwa [onsmul_zero_arg] at this
  have h2 : (onsmul (k + 1) x ≺ G.zero) ↔ (x ≺ G.zero) := by
    have := onsmul_lt_onsmul_iff k x G.zero
    rwa [onsmul_zero_arg] at this
  rcases G.lt_trichotomy G.zero x with hpos | heq | hneg
  · rw [sgnZero_pos hpos, sgnZero_pos (h1.mpr hpos)]
  · rw [← heq, onsmul_zero_arg]
  · rw [sgnZero_neg_lt hneg, sgnZero_neg_lt (h2.mpr hneg)]

/-! ### 2. Binary Coloring Sums and the Complement-Involution Theorem -/

def allBools : Nat → List (List Bool)
  | 0 => [[]]
  | n + 1 => (allBools n).map (false :: ·) ++ (allBools n).map (true :: ·)

theorem allBools_length : ∀ (n : Nat) (c : List Bool), c ∈ allBools n → c.length = n
  | 0, c, hc => by simp [allBools] at hc; subst hc; rfl
  | n + 1, c, hc => by
      simp only [allBools, List.mem_append, List.mem_map] at hc
      rcases hc with ⟨xs, hxs, rfl⟩ | ⟨xs, hxs, rfl⟩ <;>
        simp [allBools_length n xs hxs]

def listSumInt (f : List Bool → Int) : List (List Bool) → Int
  | [] => 0
  | x :: xs => f x + listSumInt f xs

theorem listSumInt_append (f : List Bool → Int) (l1 l2 : List (List Bool)) :
    listSumInt f (l1 ++ l2) = listSumInt f l1 + listSumInt f l2 := by
  induction l1 with
  | nil => simp [listSumInt]
  | cons x xs ih => simp [listSumInt, ih]; omega

theorem listSumInt_map (f : List Bool → Int) (g : List Bool → List Bool) (l : List (List Bool)) :
    listSumInt f (l.map g) = listSumInt (fun x => f (g x)) l := by
  induction l with
  | nil => rfl
  | cons x xs ih => simp [listSumInt, ih]

theorem listSumInt_add (f g : List Bool → Int) (l : List (List Bool)) :
    listSumInt (fun x => f x + g x) l = listSumInt f l + listSumInt g l := by
  induction l with
  | nil => simp [listSumInt]
  | cons x xs ih => simp [listSumInt, ih]; omega

theorem listSumInt_le_of_le (f g : List Bool → Int) (l : List (List Bool))
    (h : ∀ x ∈ l, f x ≤ g x) : listSumInt f l ≤ listSumInt g l := by
  induction l with
  | nil => simp [listSumInt]
  | cons x xs ih =>
    have hx := h x (by simp)
    have hxs := ih (fun y hy => h y (by simp [hy]))
    simp [listSumInt]; omega

theorem listSumInt_congr (f g : List Bool → Int) (l : List (List Bool))
    (h : ∀ x ∈ l, f x = g x) : listSumInt f l = listSumInt g l := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    have hx := h x (by simp)
    have hxs := ih (fun y hy => h y (by simp [hy]))
    simp [listSumInt, hx, hxs]

theorem listSumInt_const_zero (l : List (List Bool)) (f : List Bool → Int) (hf : ∀ x ∈ l, f x = 0) :
    listSumInt f l = 0 := by
  induction l with
  | nil => rfl
  | cons x xs ih => simp [listSumInt, hf x (by simp), ih (fun y hy => hf y (by simp [hy]))]

def sumAgents (n : Nat) (f : Nat → Int) : Int :=
  match n with
  | 0 => 0
  | k + 1 => sumAgents k f + f k

theorem sumAgents_le (n : Nat) (f : Nat → Int) (b : Int) (h : ∀ i < n, f i ≤ b) :
    sumAgents n f ≤ (n : Int) * b := by
  induction n with
  | zero => simp [sumAgents]
  | succ k ih =>
    have hk := h k (Nat.lt_succ_self k)
    have ih' := ih (fun i hi => h i (Nat.lt_trans hi (Nat.lt_succ_self k)))
    simp only [sumAgents]
    have hmul : (((k + 1 : Nat) : Int)) * b = (k : Int) * b + b := by
      have : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by omega
      rw [this, Int.add_mul, Int.one_mul]
    rw [hmul]; omega

theorem sumAgents_congr (m : Nat) (f g : Nat → Int) (h : ∀ i < m, f i = g i) :
    sumAgents m f = sumAgents m g := by
  induction m with
  | zero => rfl
  | succ k ih =>
    simp only [sumAgents]
    rw [ih (fun i hi => h i (Nat.lt_trans hi (Nat.lt_succ_self k))), h k (Nat.lt_succ_self k)]

theorem sumAgents_mul_const (m : Nat) (k : Int) (f : Nat → Int) :
    sumAgents m (fun i => k * f i) = k * sumAgents m f := by
  induction m with
  | zero => simp [sumAgents]
  | succ r ih => simp [sumAgents, ih, Int.mul_add]

theorem listSumInt_sumAgents (l : List (List Bool)) (n : Nat) (f : Nat → List Bool → Int) :
    listSumInt (fun c => sumAgents n (fun i => f i c)) l =
      sumAgents n (fun i => listSumInt (f i) l) := by
  induction n with
  | zero =>
    simp [sumAgents]
    induction l with
    | nil => simp [listSumInt]
    | cons x xs ih => simp [listSumInt, ih]
  | succ k ih =>
    simp only [sumAgents]
    rw [listSumInt_add, ih]

def flipAt : Nat → List Bool → List Bool
  | _, [] => []
  | 0, b :: bs => b :: bs.map (! ·)
  | k + 1, b :: bs => (! b) :: flipAt k bs

theorem listSumInt_allBools_map_not (n : Nat) (f : List Bool → Int) :
    listSumInt (fun x => f (x.map (! ·))) (allBools n) = listSumInt f (allBools n) := by
  induction n generalizing f with
  | zero => simp [allBools, listSumInt]
  | succ k ih =>
    simp only [allBools, listSumInt_append, listSumInt_map]
    have h1 := ih (fun xs => f (true :: xs))
    have h2 := ih (fun xs => f (false :: xs))
    have e1 : (fun x : List Bool => f ((false :: x).map (! ·))) = fun x => f (true :: x.map (! ·)) := rfl
    have e2 : (fun x : List Bool => f ((true :: x).map (! ·))) = fun x => f (false :: x.map (! ·)) := rfl
    rw [e1, e2, h1, h2]; omega

theorem listSumInt_allBools_flipAt (n i : Nat) (f : List Bool → Int) :
    listSumInt (fun x => f (flipAt i x)) (allBools n) = listSumInt f (allBools n) := by
  induction n generalizing i f with
  | zero => simp [allBools, listSumInt, flipAt]
  | succ k ih =>
    cases i with
    | zero =>
      simp only [allBools, listSumInt_append, listSumInt_map]
      have h1 := listSumInt_allBools_map_not k (fun xs => f (false :: xs))
      have h2 := listSumInt_allBools_map_not k (fun xs => f (true :: xs))
      have e1 : (fun x : List Bool => f (flipAt 0 (false :: x))) = fun x => f (false :: x.map (! ·)) := rfl
      have e2 : (fun x : List Bool => f (flipAt 0 (true :: x))) = fun x => f (true :: x.map (! ·)) := rfl
      rw [e1, e2, h1, h2]
    | succ m =>
      simp only [allBools, listSumInt_append, listSumInt_map]
      have h1 := ih m (fun xs => f (true :: xs))
      have h2 := ih m (fun xs => f (false :: xs))
      have e1 : (fun x : List Bool => f (flipAt (m + 1) (false :: x))) = fun x => f (true :: flipAt m x) := rfl
      have e2 : (fun x : List Bool => f (flipAt (m + 1) (true :: x))) = fun x => f (false :: flipAt m x) := rfl
      rw [e1, e2, h1, h2]; omega

def sumBlockFrom (i : Nat) (target : Bool) (f : Nat → α) (off : Nat) : List Bool → α
  | [] => G.zero
  | b :: bs =>
    let rest := sumBlockFrom i target f (off + 1) bs
    if off ≠ i ∧ b == target then f off ⊞ rest else rest

def sumAllFrom (i : Nat) (f : Nat → α) (off : Nat) : Nat → α
  | 0 => G.zero
  | m + 1 =>
    let rest := sumAllFrom i f (off + 1) m
    if off ≠ i then f off ⊞ rest else rest

def countBlockFrom (i : Nat) (target : Bool) (off : Nat) : List Bool → Nat
  | [] => 0
  | b :: bs =>
    let rest := countBlockFrom i target (off + 1) bs
    if off ≠ i ∧ b == target then rest + 1 else rest

theorem sumBlockFrom_split (i : Nat) (target : Bool) (f : Nat → α) (off : Nat) (c : List Bool) :
    (sumBlockFrom i target f off c ⊞ sumBlockFrom i (!target) f off c) = sumAllFrom i f off c.length := by
  induction c generalizing off with
  | nil => simp [sumBlockFrom, sumAllFrom, add_zero']
  | cons b bs ih =>
    simp only [sumBlockFrom, sumAllFrom, List.length_cons]
    by_cases hne : off ≠ i
    · rw [my_if_pos hne]
      cases hb : (b == target)
      · have hb2 : (b == !target) = true := by cases b <;> cases target <;> simp_all
        simp only [hb2, hne, and_false, and_true, ne_eq, not_false_eq_true, ite_false, ite_true, Bool.false_eq_true]
        calc (sumBlockFrom i target f (off + 1) bs ⊞ (f off ⊞ sumBlockFrom i (!target) f (off + 1) bs))
            = (f off ⊞ (sumBlockFrom i target f (off + 1) bs ⊞ sumBlockFrom i (!target) f (off + 1) bs)) := by
                rw [← add_assoc', add_comm' _ (f off), add_assoc']
          _ = (f off ⊞ sumAllFrom i f (off + 1) bs.length) := by rw [ih]
      · have hb2 : (b == !target) = false := by cases b <;> cases target <;> simp_all
        simp only [hb2, hne, and_true, and_false, ne_eq, not_false_eq_true, ite_true, ite_false, Bool.false_eq_true]
        rw [add_assoc', ih]
    · have hf1 : ¬ (off ≠ i ∧ (b == target)) := fun h => hne h.1
      have hf2 : ¬ (off ≠ i ∧ (b == !target)) := fun h => hne h.1
      rw [my_if_neg hf1, my_if_neg hf2, my_if_neg hne]
      exact ih (off + 1)

theorem onsmul_sumBlockFrom (i : Nat) (target : Bool) (f : Nat → α) (off : Nat) (c : List Bool) (k : Nat) :
    onsmul k (sumBlockFrom i target f off c) = sumBlockFrom i target (fun j => onsmul k (f j)) off c := by
  induction c generalizing off with
  | nil => simp [sumBlockFrom, onsmul_zero_arg]
  | cons b bs ih =>
    simp only [sumBlockFrom]
    by_cases hcond : (off ≠ i ∧ (b == target) = true)
    · rw [my_if_pos hcond, my_if_pos hcond, onsmul_add, ih]
    · rw [my_if_neg hcond, my_if_neg hcond, ih]

theorem sumBlockFrom_sub (i : Nat) (target : Bool) (f g : Nat → α) (off : Nat) (c : List Bool) :
    sumBlockFrom i target (fun j => f j ⊟ g j) off c =
      (sumBlockFrom i target f off c ⊟ sumBlockFrom i target g off c) := by
  induction c generalizing off with
  | nil => simp [sumBlockFrom, neg_zero_eq, add_zero']
  | cons b bs ih =>
    simp only [sumBlockFrom]
    by_cases hcond : (off ≠ i ∧ (b == target) = true)
    · rw [my_if_pos hcond, my_if_pos hcond, my_if_pos hcond, ih, neg_add', add_assoc', add_assoc']
      congr 1
      rw [← add_assoc' (sumBlockFrom i target f (off + 1) bs), add_comm' _ (⊝ g off), add_assoc']
    · rw [my_if_neg hcond, my_if_neg hcond, my_if_neg hcond, ih]

theorem sumBlockFrom_const (i : Nat) (target : Bool) (v : α) (off : Nat) (c : List Bool) :
    sumBlockFrom i target (fun _ => v) off c = onsmul (countBlockFrom i target off c) v := by
  induction c generalizing off with
  | nil => simp [sumBlockFrom, countBlockFrom, onsmul]
  | cons b bs ih =>
    simp only [sumBlockFrom, countBlockFrom]
    by_cases hcond : (off ≠ i ∧ (b == target) = true)
    · rw [my_if_pos hcond, my_if_pos hcond]
      simp only [onsmul, ih (off + 1), add_comm']
    · rw [my_if_neg hcond, my_if_neg hcond]
      exact ih (off + 1)

def colorAt : List Bool → Nat → Bool
  | [], _ => false
  | b :: _, 0 => b
  | _ :: bs, k + 1 => colorAt bs k

theorem colorAt_flipAt (i : Nat) (c : List Bool) : colorAt (flipAt i c) i = colorAt c i := by
  induction i generalizing c with
  | zero => cases c <;> simp [flipAt, colorAt]
  | succ k ih => cases c <;> simp [flipAt, colorAt, ih]

theorem sumBlockFrom_map_not (i : Nat) (target : Bool) (f : Nat → α) (off : Nat) (c : List Bool) :
    sumBlockFrom i target f off (c.map (! ·)) = sumBlockFrom i (!target) f off c := by
  induction c generalizing off with
  | nil => rfl
  | cons b bs ih =>
    simp only [List.map_cons, sumBlockFrom]
    have hbeq : ((!b) == target) = (b == !target) := by cases b <;> cases target <;> rfl
    rw [hbeq, ih]

theorem sumBlockFrom_flipAt (i : Nat) (target : Bool) (f : Nat → α) (off : Nat) (c : List Bool)
    (hi : off ≤ i) :
    sumBlockFrom i target f off (flipAt (i - off) c) = sumBlockFrom i (!target) f off c := by
  induction c generalizing off with
  | nil => cases (i - off) <;> rfl
  | cons b bs ih =>
    by_cases heq : off = i
    · subst heq
      rw [Nat.sub_self]
      simp only [flipAt, sumBlockFrom, ne_eq, not_true_eq_false, false_and, ite_false]
      exact sumBlockFrom_map_not off target f (off + 1) bs
    · have hsub : i - off = (i - (off + 1)) + 1 := by omega
      rw [hsub]
      simp only [flipAt, sumBlockFrom]
      have hbeq : ((!b) == target) = (b == !target) := by cases b <;> cases target <;> rfl
      rw [hbeq, ih (off + 1) (by omega)]

theorem countBlockFrom_map_not (i : Nat) (target : Bool) (off : Nat) (c : List Bool) :
    countBlockFrom i target off (c.map (! ·)) = countBlockFrom i (!target) off c := by
  induction c generalizing off with
  | nil => rfl
  | cons b bs ih =>
    simp only [List.map_cons, countBlockFrom]
    have hbeq : ((!b) == target) = (b == !target) := by cases b <;> cases target <;> rfl
    rw [hbeq, ih]

theorem countBlockFrom_flipAt (i : Nat) (target : Bool) (off : Nat) (c : List Bool) (hi : off ≤ i) :
    countBlockFrom i target off (flipAt (i - off) c) = countBlockFrom i (!target) off c := by
  induction c generalizing off with
  | nil => cases (i - off) <;> rfl
  | cons b bs ih =>
    by_cases heq : off = i
    · subst heq
      rw [Nat.sub_self]
      simp only [flipAt, countBlockFrom, ne_eq, not_true_eq_false, false_and, ite_false]
      exact countBlockFrom_map_not off target (off + 1) bs
    · have hsub : i - off = (i - (off + 1)) + 1 := by omega
      rw [hsub]
      simp only [flipAt, countBlockFrom]
      have hbeq : ((!b) == target) = (b == !target) := by cases b <;> cases target <;> rfl
      rw [hbeq, ih (off + 1) (by omega)]

theorem countBlockFrom_split (i : Nat) (target : Bool) (off : Nat) (c : List Bool)
    (hi : off ≤ i) (hlt : i < off + c.length) :
    countBlockFrom i target off c + countBlockFrom i (!target) off c + 1 = c.length := by
  induction c generalizing off with
  | nil => simp only [List.length_nil, Nat.add_zero] at hlt; omega
  | cons b bs ih =>
    simp only [countBlockFrom, List.length_cons]
    by_cases heq : off = i
    · subst heq
      simp only [ne_eq, not_true_eq_false, false_and, ite_false]
      have hz : ∀ (t : Bool) (k : Nat) (l : List Bool), k > off →
          countBlockFrom off t k l + countBlockFrom off (!t) k l = l.length := by
        intro t k l hk
        induction l generalizing k with
        | nil => rfl
        | cons x xs ihx =>
          have hne : k ≠ off := by omega
          simp only [countBlockFrom, List.length_cons]
          cases hx : (x == t)
          · have hx2 : (x == !t) = true := by cases x <;> cases t <;> simp_all
            simp only [hx2, hne, and_false, and_true, ne_eq, not_false_eq_true, ite_false, ite_true, Bool.false_eq_true]
            have hih := ihx (k + 1) (by omega); omega
          · have hx2 : (x == !t) = false := by cases x <;> cases t <;> simp_all
            simp only [hx2, hne, and_true, and_false, ne_eq, not_false_eq_true, ite_true, ite_false, Bool.false_eq_true]
            have hih := ihx (k + 1) (by omega); omega
      have h := hz target (off + 1) bs (by omega)
      omega
    · have hlt2 : i < (off + 1) + bs.length := by simp only [List.length_cons] at hlt; omega
      have ih' := ih (off + 1) (by omega) hlt2
      cases hb : (b == target)
      · have hb2 : (b == !target) = true := by cases b <;> cases target <;> simp_all
        simp only [hb2, heq, and_false, and_true, ne_eq, not_false_eq_true, ite_false, ite_true, Bool.false_eq_true]
        omega
      · have hb2 : (b == !target) = false := by cases b <;> cases target <;> simp_all
        simp only [hb2, heq, and_true, and_false, ne_eq, not_false_eq_true, ite_true, ite_false, Bool.false_eq_true]
        omega

noncomputable def mfhgVote (n : Nat) (w : Nat → Nat → α) (i : Nat) (c : List Bool) : Int :=
  let ci := colorAt c i
  let k := countBlockFrom i ci 0 c
  let S := sumAllFrom i (w i) 0 n
  if k = 0 then sgnZero S
  else
    let P := sumBlockFrom i ci (w i) 0 c
    sgnZero (onsmul k S ⊟ onsmul (n - 1) P)

theorem mfhgVote_allSame (n : Nat) (w : Nat → Nat → α) (i : Nat) (c : List Bool)
    (hc : c.length = n) (hn : 2 ≤ n) (hi : i < n)
    (hk : countBlockFrom i (colorAt c i) 0 c = n - 1) :
    mfhgVote n w i c = 0 := by
  unfold mfhgVote
  simp only [hk]
  have hne : n - 1 ≠ 0 := by omega
  simp only [hne, ite_false]
  have hother : countBlockFrom i (!(colorAt c i)) 0 c = 0 := by
    have hs := countBlockFrom_split i (colorAt c i) 0 c (Nat.zero_le i) (by rw [hc]; omega)
    rw [hk, hc] at hs; omega
  have hPzero : sumBlockFrom i (!(colorAt c i)) (w i) 0 c = G.zero := by
    have : ∀ (off : Nat) (l : List Bool), countBlockFrom i (!(colorAt c i)) off l = 0 →
        sumBlockFrom i (!(colorAt c i)) (w i) off l = G.zero := by
      intro off l hl
      induction l generalizing off with
      | nil => rfl
      | cons b bs ih =>
        simp only [countBlockFrom, sumBlockFrom] at hl ⊢
        by_cases hcond : (off ≠ i ∧ b == !(colorAt c i))
        · rw [my_if_pos hcond] at hl; omega
        · rw [my_if_neg hcond] at hl ⊢; exact ih (off + 1) hl
    exact this 0 c hother
  have hsplit := sumBlockFrom_split i (colorAt c i) (w i) 0 c
  rw [hPzero, add_zero', hc] at hsplit
  rw [hsplit, add_right_neg', sgnZero_zero]

theorem mfhgVote_pair_identity (n : Nat) (w : Nat → Nat → α) (i : Nat) (c : List Bool)
    (hc : c.length = n) (hn : 2 ≤ n) (hi : i < n) :
    mfhgVote n w i c + mfhgVote n w i (flipAt i c) =
      if (countBlockFrom i (colorAt c i) 0 c = 0 ∨ countBlockFrom i (colorAt c i) 0 c = n - 1)
      then sgnZero (sumAllFrom i (w i) 0 n) else 0 := by
  have hlen_flip : (flipAt i c).length = n := by
    have : ∀ (k : Nat) (l : List Bool), (flipAt k l).length = l.length := by
      intro k l; induction k generalizing l with
      | zero => cases l <;> simp [flipAt]
      | succ m ihm => cases l <;> simp [flipAt, ihm]
    rw [this, hc]
  have hcol : colorAt (flipAt i c) i = colorAt c i := colorAt_flipAt i c
  have hk_flip : countBlockFrom i (colorAt (flipAt i c) i) 0 (flipAt i c) =
      countBlockFrom i (!(colorAt c i)) 0 c := by
    rw [hcol]
    have h := countBlockFrom_flipAt i (colorAt c i) 0 c (Nat.zero_le i)
    simp only [Nat.sub_zero] at h
    exact h
  have hsplit_cnt := countBlockFrom_split i (colorAt c i) 0 c (Nat.zero_le i) (by rw [hc]; omega)
  rw [hc] at hsplit_cnt
  by_cases h0 : countBlockFrom i (colorAt c i) 0 c = 0
  · have hkf : countBlockFrom i (colorAt (flipAt i c) i) 0 (flipAt i c) = n - 1 := by rw [hk_flip]; omega
    have hv1 : mfhgVote n w i c = sgnZero (sumAllFrom i (w i) 0 n) := by
      unfold mfhgVote; simp [h0]
    have hv2 : mfhgVote n w i (flipAt i c) = 0 :=
      mfhgVote_allSame n w i (flipAt i c) hlen_flip hn hi hkf
    simp [h0, hv1, hv2]
  · by_cases hn1 : countBlockFrom i (colorAt c i) 0 c = n - 1
    · have hkf : countBlockFrom i (colorAt (flipAt i c) i) 0 (flipAt i c) = 0 := by rw [hk_flip]; omega
      have hv1 : mfhgVote n w i c = 0 := mfhgVote_allSame n w i c hc hn hi hn1
      have hv2 : mfhgVote n w i (flipAt i c) = sgnZero (sumAllFrom i (w i) 0 n) := by
        unfold mfhgVote; simp [hkf]
      simp [hn1, hv1, hv2]
    · have hkf : countBlockFrom i (colorAt (flipAt i c) i) 0 (flipAt i c) ≠ 0 := by rw [hk_flip]; omega
      have hnot : ¬ (countBlockFrom i (colorAt c i) 0 c = 0 ∨ countBlockFrom i (colorAt c i) 0 c = n - 1) := by
        intro h; rcases h with h | h <;> contradiction
      simp only [hnot, ite_false]
      let S := sumAllFrom i (w i) 0 n
      let a := fun j => S ⊟ onsmul (n - 1) (w i j)
      have hv1 : mfhgVote n w i c = sgnZero (sumBlockFrom i (colorAt c i) a 0 c) := by
        unfold mfhgVote
        simp only [h0, ite_false]
        rw [sumBlockFrom_sub, sumBlockFrom_const, ← onsmul_sumBlockFrom]
      have hv2 : mfhgVote n w i (flipAt i c) = sgnZero (sumBlockFrom i (!(colorAt c i)) a 0 c) := by
        unfold mfhgVote
        simp only [hkf, ite_false]
        rw [hcol]
        have hf := sumBlockFrom_flipAt i (colorAt c i) (w i) 0 c (Nat.zero_le i)
        simp only [Nat.sub_zero] at hf
        have hcf : countBlockFrom i (colorAt c i) 0 (flipAt i c) = countBlockFrom i (!(colorAt c i)) 0 c := by
          have h := countBlockFrom_flipAt i (colorAt c i) 0 c (Nat.zero_le i)
          simpa only [Nat.sub_zero] using h
        rw [hf, hcf, sumBlockFrom_sub, sumBlockFrom_const, ← onsmul_sumBlockFrom]
      have ha_sum : sumAllFrom i a 0 n = G.zero := by
        have hS1 : sumAllFrom i (fun _ => S) 0 n = onsmul (n - 1) S := by
          have hgen : ∀ (m off : Nat), off ≤ i → i < off + m →
              sumAllFrom i (fun _ => S) off m = onsmul (m - 1) S := by
            intro m off ho1 ho2
            induction m generalizing off with
            | zero => omega
            | succ r ihr =>
              simp only [sumAllFrom]
              by_cases heq : off = i
              · subst heq
                simp only [ne_eq, not_true_eq_false, ite_false]
                have hgt : ∀ (r' k' : Nat), k' > off → sumAllFrom off (fun _ => S) k' r' = onsmul r' S := by
                  intro r' k' hk'
                  induction r' generalizing k' with
                  | zero => rfl
                  | succ s ihs =>
                    have hne : k' ≠ off := by omega
                    simp only [sumAllFrom]
                    rw [my_if_pos hne, ihs (k' + 1) (by omega)]
                    simp [onsmul, add_comm']
                exact hgt r (off + 1) (by omega)
              · rw [my_if_pos (show off ≠ i from heq)]
                have ihr' := ihr (off + 1) (by omega) (by omega)
                rw [ihr']
                have hr1 : (r + 1) - 1 = (r - 1) + 1 := by omega
                rw [hr1]; simp [onsmul, add_comm']
          exact hgen n 0 (Nat.zero_le i) (by omega)
        have hsub_all : ∀ (m off : Nat) (f g : Nat → α),
            sumAllFrom i (fun j => f j ⊟ g j) off m = (sumAllFrom i f off m ⊟ sumAllFrom i g off m) := by
          intro m off f g
          induction m generalizing off with
          | zero => simp [sumAllFrom, neg_zero_eq, add_zero']
          | succ r ihr =>
            simp only [sumAllFrom]
            by_cases hne : off ≠ i
            · rw [my_if_pos hne, my_if_pos hne, my_if_pos hne, ihr, neg_add', add_assoc', add_assoc']
              congr 1; rw [← add_assoc' (sumAllFrom i f (off + 1) r), add_comm' _ (⊝ g off), add_assoc']
            · rw [my_if_neg hne, my_if_neg hne, my_if_neg hne, ihr]
        have hmul_all : ∀ (m off : Nat) (f : Nat → α) (r : Nat),
            onsmul r (sumAllFrom i f off m) = sumAllFrom i (fun j => onsmul r (f j)) off m := by
          intro m off f r
          induction m generalizing off with
          | zero => simp [sumAllFrom, onsmul_zero_arg]
          | succ s ihs =>
            simp only [sumAllFrom]
            by_cases hne : off ≠ i
            · rw [my_if_pos hne, my_if_pos hne, onsmul_add, ihs]
            · rw [my_if_neg hne, my_if_neg hne, ihs]
        rw [hsub_all, hS1, ← hmul_all]
        exact add_right_neg' _
      have htot := sumBlockFrom_split i (colorAt c i) a 0 c
      rw [hc, ha_sum] at htot
      rw [hv1, hv2]
      exact sgnZero_add_zero htot

def allEqVal (t : Bool) : List Bool → Bool
  | [] => true
  | b :: bs => (b == t) && allEqVal t bs

def isSpecialAt (i : Nat) (c : List Bool) : Bool :=
  let othersFalse := countBlockFrom i false 0 c
  let othersTrue := countBlockFrom i true 0 c
  (othersFalse == 0) || (othersTrue == 0)

theorem isSpecialAt_iff_counts (n i : Nat) (c : List Bool)
    (hc : c.length = n) (hn : 2 ≤ n) (hi : i < n) :
    isSpecialAt i c = true ↔
      (countBlockFrom i (colorAt c i) 0 c = 0 ∨ countBlockFrom i (colorAt c i) 0 c = n - 1) := by
  have hs := countBlockFrom_split i false 0 c (Nat.zero_le i) (by rw [hc]; omega)
  rw [hc] at hs
  simp only [isSpecialAt, Bool.or_eq_true, beq_iff_eq]
  cases hci : colorAt c i
  · simp at hs ⊢; omega
  · simp at hs ⊢; omega

def allOthersEq (i off : Nat) (t : Bool) : List Bool → Bool
  | [] => true
  | b :: bs => (if off ≠ i then (b == t) else true) && allOthersEq i (off + 1) t bs

theorem allOthersEq_iff_countZero (i off : Nat) (t : Bool) (c : List Bool) :
    allOthersEq i off t c = true ↔ countBlockFrom i (!t) off c = 0 := by
  induction c generalizing off with
  | nil => simp [allOthersEq, countBlockFrom]
  | cons b bs ih =>
    simp only [allOthersEq, countBlockFrom]
    by_cases hne : off ≠ i
    · have hb : (b == t) = !(b == !t) := by cases b <;> cases t <;> rfl
      rw [my_if_pos hne, hb]
      cases hbt : (b == !t)
      · simp only [hne, ne_eq, not_false_eq_true, and_false, Bool.false_eq_true, ite_false]
        simp [ih (off + 1)]
      · simp only [hne, ne_eq, not_false_eq_true, and_true, ite_true]
        simp
    · have hcond : ¬ (off ≠ i ∧ (b == !t)) := fun h => hne h.1
      rw [my_if_neg hne, my_if_neg hcond]
      simp [ih (off + 1)]

theorem listSumInt_allEqVal (m : Nat) (t : Bool) (v : Int) :
    listSumInt (fun c => if allEqVal t c then v else 0) (allBools m) = v := by
  induction m with
  | zero => simp [allBools, allEqVal, listSumInt]
  | succ r ihr =>
    simp only [allBools, listSumInt_append, listSumInt_map]
    cases t
    · have eF : listSumInt (fun x => if allEqVal false (false :: x) then v else 0) (allBools r) = v := by
        have hcon : (fun x => if allEqVal false (false :: x) then v else 0) =
            (fun x => if allEqVal false x then v else 0) := by funext x; simp [allEqVal]
        rw [hcon]; exact ihr
      have eT : listSumInt (fun x => if allEqVal false (true :: x) then v else 0) (allBools r) = 0 :=
        listSumInt_const_zero _ _ (fun x _ => by simp [allEqVal])
      rw [eF, eT]; omega
    · have eF : listSumInt (fun x => if allEqVal true (false :: x) then v else 0) (allBools r) = 0 :=
        listSumInt_const_zero _ _ (fun x _ => by simp [allEqVal])
      have eT : listSumInt (fun x => if allEqVal true (true :: x) then v else 0) (allBools r) = v := by
        have hcon : (fun x => if allEqVal true (true :: x) then v else 0) =
            (fun x => if allEqVal true x then v else 0) := by funext x; simp [allEqVal]
        rw [hcon]; exact ihr
      rw [eF, eT]; omega

theorem allOthersEq_gt (i off : Nat) (t : Bool) (c : List Bool) (hgt : i < off) :
    allOthersEq i off t c = allEqVal t c := by
  induction c generalizing off with
  | nil => rfl
  | cons b bs ih =>
    have hne : off ≠ i := by omega
    simp [allOthersEq, allEqVal, hne, ih (off + 1) (by omega)]

theorem sum_allOthersEq_general (m i off : Nat) (t : Bool) (v : Int)
    (h1 : off ≤ i) (h2 : i < off + m) :
    listSumInt (fun c => if allOthersEq i off t c then v else 0) (allBools m) = 2 * v := by
  induction m generalizing off with
  | zero => simp only [Nat.add_zero] at h2; omega
  | succ r ihr =>
    simp only [allBools, listSumInt_append, listSumInt_map]
    by_cases heq : off = i
    · subst heq
      have hF : listSumInt (fun x => if allOthersEq off off t (false :: x) then v else 0) (allBools r) = v := by
        have hcon : (fun x => if allOthersEq off off t (false :: x) then v else 0) =
            (fun x => if allEqVal t x then v else 0) := by
          funext x; simp [allOthersEq, allOthersEq_gt off (off + 1) t x (by omega)]
        rw [hcon]; exact listSumInt_allEqVal r t v
      have hT : listSumInt (fun x => if allOthersEq off off t (true :: x) then v else 0) (allBools r) = v := by
        have hcon : (fun x => if allOthersEq off off t (true :: x) then v else 0) =
            (fun x => if allEqVal t x then v else 0) := by
          funext x; simp [allOthersEq, allOthersEq_gt off (off + 1) t x (by omega)]
        rw [hcon]; exact listSumInt_allEqVal r t v
      rw [hF, hT]; omega
    · have hne : off ≠ i := heq
      have h1' : off + 1 ≤ i := by omega
      have h2' : i < (off + 1) + r := by omega
      have ihr' := ihr (off + 1) h1' h2'
      cases t
      · have hF : listSumInt (fun x => if allOthersEq i off false (false :: x) then v else 0) (allBools r) = 2 * v := by
          have hcon : (fun x => if allOthersEq i off false (false :: x) then v else 0) =
              (fun x => if allOthersEq i (off + 1) false x then v else 0) := by
            funext x; simp [allOthersEq, hne]
          rw [hcon]; exact ihr'
        have hT : listSumInt (fun x => if allOthersEq i off false (true :: x) then v else 0) (allBools r) = 0 :=
          listSumInt_const_zero _ _ (fun x _ => by simp [allOthersEq, hne])
        rw [hF, hT]; omega
      · have hF : listSumInt (fun x => if allOthersEq i off true (false :: x) then v else 0) (allBools r) = 0 :=
          listSumInt_const_zero _ _ (fun x _ => by simp [allOthersEq, hne])
        have hT : listSumInt (fun x => if allOthersEq i off true (true :: x) then v else 0) (allBools r) = 2 * v := by
          have hcon : (fun x => if allOthersEq i off true (true :: x) then v else 0) =
              (fun x => if allOthersEq i (off + 1) true x then v else 0) := by
            funext x; simp [allOthersEq, hne]
          rw [hcon]; exact ihr'
        rw [hF, hT]; omega

theorem disjoint_allOthersEq (i : Nat) (c : List Bool) (hc : 2 ≤ c.length) (hi : i < c.length) :
    ¬ (allOthersEq i 0 false c = true ∧ allOthersEq i 0 true c = true) := by
  intro ⟨hF, hT⟩
  rw [allOthersEq_iff_countZero] at hF hT
  simp only [Bool.not_false, Bool.not_true] at hF hT
  have hs := countBlockFrom_split i false 0 c (Nat.zero_le i) (by omega)
  simp only [Bool.not_false] at hs
  rw [hF, hT] at hs
  omega

theorem sum_isSpecialAt (n i : Nat) (s : Int) (hn : 2 ≤ n) (hi : i < n) :
    listSumInt (fun c => if isSpecialAt i c then s else 0) (allBools n) = 4 * s := by
  have hcon : listSumInt (fun c => if isSpecialAt i c then s else 0) (allBools n) =
      listSumInt (fun c => (if allOthersEq i 0 false c then s else 0) +
                           (if allOthersEq i 0 true c then s else 0)) (allBools n) := by
    apply listSumInt_congr
    intro c hc
    have hlen : c.length = n := allBools_length n c hc
    have hdisj := disjoint_allOthersEq i c (by omega) (by omega)
    have hF : allOthersEq i 0 false c = true ↔ countBlockFrom i true 0 c = 0 := by
      have := allOthersEq_iff_countZero i 0 false c; simpa using this
    have hT : allOthersEq i 0 true c = true ↔ countBlockFrom i false 0 c = 0 := by
      have := allOthersEq_iff_countZero i 0 true c; simpa using this
    simp only [isSpecialAt, Bool.or_eq_true, beq_iff_eq]
    by_cases hf : allOthersEq i 0 false c = true
    · have hnt : allOthersEq i 0 true c = false := Bool.eq_false_iff.mpr (fun ht => hdisj ⟨hf, ht⟩)
      have hcf : countBlockFrom i true 0 c = 0 := hF.mp hf
      simp [hf, hnt, hcf]
    · have hf_false : allOthersEq i 0 false c = false := Bool.eq_false_iff.mpr hf
      have hcf_ne : countBlockFrom i true 0 c ≠ 0 := fun h0 => hf (hF.mpr h0)
      by_cases ht : allOthersEq i 0 true c = true
      · have hct : countBlockFrom i false 0 c = 0 := hT.mp ht
        simp [hf_false, ht, hct]
      · have ht_false : allOthersEq i 0 true c = false := Bool.eq_false_iff.mpr ht
        have hct_ne : countBlockFrom i false 0 c ≠ 0 := fun h0 => ht (hT.mpr h0)
        simp [hf_false, ht_false, hcf_ne, hct_ne]
  rw [hcon, listSumInt_add]
  have h1 := sum_allOthersEq_general n i 0 false s (Nat.zero_le i) (by omega)
  have h2 := sum_allOthersEq_general n i 0 true s (Nat.zero_le i) (by omega)
  rw [h1, h2]; omega

theorem agent_vote_sum_invariant (n : Nat) (w : Nat → Nat → α) (i : Nat) (hn : 2 ≤ n) (hi : i < n) :
    listSumInt (mfhgVote n w i) (allBools n) = 2 * sgnZero (sumAllFrom i (w i) 0 n) := by
  have h2 : 2 * listSumInt (mfhgVote n w i) (allBools n) =
      listSumInt (fun c => mfhgVote n w i c + mfhgVote n w i (flipAt i c)) (allBools n) := by
    rw [listSumInt_add, listSumInt_allBools_flipAt n i (mfhgVote n w i)]; omega
  have hpair : listSumInt (fun c => mfhgVote n w i c + mfhgVote n w i (flipAt i c)) (allBools n) =
      listSumInt (fun c => if isSpecialAt i c then sgnZero (sumAllFrom i (w i) 0 n) else 0) (allBools n) := by
    apply listSumInt_congr
    intro c hc
    have hlen := allBools_length n c hc
    rw [mfhgVote_pair_identity n w i c hlen hn hi]
    have hsp := isSpecialAt_iff_counts n i c hlen hn hi
    by_cases hs : isSpecialAt i c = true
    · simp [hs, hsp.mp hs]
    · have hsf : isSpecialAt i c = false := Bool.eq_false_iff.mpr hs
      have hnot : ¬ (countBlockFrom i (colorAt c i) 0 c = 0 ∨ countBlockFrom i (colorAt c i) 0 c = n - 1) :=
        fun h => hs (hsp.mpr h)
      simp [hsf, hnot]
  rw [hpair, sum_isSpecialAt n i _ hn hi] at h2
  omega

noncomputable def grandBipartMargin (n : Nat) (w : Nat → Nat → α) (c : List Bool) : Int :=
  sumAgents n (fun i => mfhgVote n w i c)

theorem grandBipartMargin_sum_invariant (n : Nat) (w : Nat → Nat → α) (hn : 2 ≤ n) :
    listSumInt (grandBipartMargin n w) (allBools n) =
      2 * sumAgents n (fun i => sgnZero (sumAllFrom i (w i) 0 n)) := by
  unfold grandBipartMargin
  rw [listSumInt_sumAgents]
  rw [sumAgents_congr n _ (fun i => 2 * sgnZero (sumAllFrom i (w i) 0 n))
      (fun i hi => agent_vote_sum_invariant n w i hn hi)]
  exact sumAgents_mul_const n 2 _

def isNonConst (c : List Bool) : Prop :=
  allEqVal false c = false ∧ allEqVal true c = false

theorem grandBipartMargin_const (n : Nat) (w : Nat → Nat → α) (hn : 2 ≤ n)
    (c : List Bool) (hc : c.length = n) (hconst : ¬ isNonConst c) :
    grandBipartMargin n w c = 0 := by
  unfold grandBipartMargin
  have hz : ∀ m ≤ n, sumAgents m (fun i => mfhgVote n w i c) = 0 := by
    intro m hm
    induction m with
    | zero => rfl
    | succ k ih =>
      simp only [sumAgents, ih (Nat.le_of_lt hm)]
      have hik : k < n := hm
      have hk_max : countBlockFrom k (colorAt c k) 0 c = n - 1 := by
        have ht : allEqVal false c = true ∨ allEqVal true c = true := by
          unfold isNonConst at hconst
          cases h1 : allEqVal false c <;> cases h2 : allEqVal true c <;> simp_all
        have hconst_cnt : ∀ (b : Bool) (off : Nat) (l : List Bool),
            allEqVal b l = true → off ≤ k → k < off + l.length →
            countBlockFrom k b off l = l.length - 1 := by
          intro b off l hl ho1 ho2
          induction l generalizing off with
          | nil => simp only [Nat.add_zero, List.length_nil] at ho2; omega
          | cons x xs ihx =>
            simp only [allEqVal, Bool.and_eq_true, beq_iff_eq] at hl
            rcases hl with ⟨rfl, hxs⟩
            simp only [countBlockFrom, beq_self_eq_true, and_true, List.length_cons]
            by_cases heq : off = k
            · subst heq
              simp only [ne_eq, not_true_eq_false, ite_false]
              have hall : ∀ (k' : Nat) (l' : List Bool), allEqVal x l' = true → off < k' →
                  countBlockFrom off x k' l' = l'.length := by
                intro k' l' hl' hk'
                induction l' generalizing k' with
                | nil => rfl
                | cons y ys ihy =>
                  simp only [allEqVal, Bool.and_eq_true, beq_iff_eq] at hl'
                  rcases hl' with ⟨rfl, hys⟩
                  have hne : k' ≠ off := by omega
                  simp [countBlockFrom, hne, ihy (k' + 1) hys (by omega)]
              rw [hall (off + 1) xs hxs (by omega)]; omega
            · have hlt2 : k < (off + 1) + xs.length := by simp at ho2; omega
              simp only [heq, ne_eq, not_false_eq_true, ite_true, ihx (off + 1) hxs (by omega) hlt2]
              have : 1 ≤ xs.length := by simp at ho2; omega
              omega
        have hcol_const : ∀ (b : Bool) (idx : Nat) (l : List Bool),
            allEqVal b l = true → idx < l.length → colorAt l idx = b := by
          intro b idx l hl hidx
          induction idx generalizing l with
          | zero => cases l with | nil => simp at hidx | cons x xs => simp [allEqVal] at hl; simp [colorAt, hl.1]
          | succ r ihr => cases l with | nil => simp at hidx | cons x xs => simp [allEqVal] at hl; simp [colorAt]; exact ihr xs hl.2 (by simp at hidx; omega)
        rcases ht with hF | hT
        · rw [hcol_const false k c hF (by rw [hc]; exact hik)]
          rw [hconst_cnt false 0 c hF (Nat.zero_le k) (by rw [hc]; omega), hc]
        · rw [hcol_const true k c hT (by rw [hc]; exact hik)]
          rw [hconst_cnt true 0 c hT (Nat.zero_le k) (by rw [hc]; omega), hc]
      rw [mfhgVote_allSame n w k c hc hn hik hk_max]; rfl
  exact hz n (Nat.le_refl n)

theorem allBools_length_list (n : Nat) : (allBools n).length = 2 ^ n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [allBools, List.length_append, List.length_map, ih, Nat.pow_succ]
    omega

theorem two_pow_gt_two_mul_add_two (n : Nat) (hn : 4 ≤ n) : 2 ^ n > 2 * n + 2 := by
  induction n with
  | zero => omega
  | succ k ih =>
    by_cases hk4 : 4 ≤ k
    · have ih' := ih hk4
      rw [Nat.pow_succ]; omega
    · have : k = 3 := by omega
      subst this; decide

/-- UNIVERSAL NO-GRAND-COALITION IMPOSSIBILITY FOR ALL `n ≥ 4` AND ALL `OrderedAbGroup α`! -/
theorem no_grand_sp_ge_4 (n : Nat) (w : Nat → Nat → α) (hn : 4 ≤ n) :
    ¬ (∀ c ∈ allBools n, isNonConst c → 1 ≤ grandBipartMargin n w c) := by
  intro hall
  have hlow : listSumInt (fun c => if allEqVal false c || allEqVal true c then 0 else 1) (allBools n) ≤
      listSumInt (grandBipartMargin n w) (allBools n) := by
    apply listSumInt_le_of_le
    intro c hc
    have hlen := allBools_length n c hc
    by_cases hnc : isNonConst c
    · have h1 : allEqVal false c = false := hnc.1
      have h2 : allEqVal true c = false := hnc.2
      simp only [h1, h2, Bool.or_self]
      exact hall c hc hnc
    · have h0 := grandBipartMargin_const n w (by omega) c hlen hnc
      have hdisj : allEqVal false c = true ∨ allEqVal true c = true := by
        unfold isNonConst at hnc
        cases ha : allEqVal false c <;> cases hb : allEqVal true c <;> simp_all
      rcases hdisj with hF | hT
      · simp [hF, h0]
      · simp [hT, h0]
  have hcount : listSumInt (fun c => if allEqVal false c || allEqVal true c then 0 else 1) (allBools n) =
      ((allBools n).length : Int) - 2 := by
    have hsplit : listSumInt (fun c => (if allEqVal false c || allEqVal true c then 0 else 1) +
                                        (if allEqVal false c then 1 else 0) +
                                        (if allEqVal true c then 1 else 0)) (allBools n) =
        ((allBools n).length : Int) := by
      have h1 : ∀ c ∈ allBools n, (if allEqVal false c || allEqVal true c then (0 : Int) else 1) +
          (if allEqVal false c then 1 else 0) + (if allEqVal true c then 1 else 0) = 1 := by
        intro c hc
        have hlen := allBools_length n c hc
        have hnotboth : ¬ (allEqVal false c = true ∧ allEqVal true c = true) := by
          intro ⟨hF, hT⟩
          cases c with
          | nil => simp at hlen; omega
          | cons b bs =>
            simp only [allEqVal, Bool.and_eq_true, beq_iff_eq] at hF hT
            have hf1 : b = false := hF.1
            have ht1 : b = true := hT.1
            rw [hf1] at ht1; contradiction
        cases ha : allEqVal false c <;> cases hb : allEqVal true c <;> simp_all
      rw [listSumInt_congr _ (fun _ => 1) _ h1]
      clear h1 hlow hall
      induction (allBools n) with
      | nil => rfl
      | cons x xs ih => simp [listSumInt, ih]; omega
    rw [listSumInt_add, listSumInt_add, listSumInt_allEqVal, listSumInt_allEqVal] at hsplit
    omega
  have hinv := grandBipartMargin_sum_invariant n w (by omega)
  have hup : sumAgents n (fun i => sgnZero (sumAllFrom i (w i) 0 n)) ≤ (n : Int) := by
    have hle := sumAgents_le n (fun i => sgnZero (sumAllFrom i (w i) 0 n)) 1
      (fun i _ => sgnZero_le_one _)
    omega
  have hlen := allBools_length_list n
  have hpow := two_pow_gt_two_mul_add_two n hn
  omega

theorem induced_block_ceiling_le_3 (m : Nat) (w_sub : Nat → Nat → α)
    (hsp : ∀ c ∈ allBools m, isNonConst c → 1 ≤ grandBipartMargin m w_sub c) : m ≤ 3 := by
  by_cases hm : 4 ≤ m
  · exact absurd hsp (no_grand_sp_ge_4 m w_sub hm)
  · omega

/-! ### 3. Symmetric 3-Agent Uniformity (`w_01 = w_02 = w_12 > 0`) over arbitrary `OrderedAbGroup α` -/

theorem sym3_grand_sp_iff_uniform_pos (a b c : α) :
    let m0 := sgnZero (b ⊞ c) + sgnZero (c ⊟ a) + sgnZero (b ⊟ a)
    let m1 := sgnZero (c ⊞ a) + sgnZero (c ⊟ b) + sgnZero (a ⊟ b)
    let m2 := sgnZero (a ⊞ b) + sgnZero (b ⊟ c) + sgnZero (a ⊟ c)
    (1 ≤ m0 ∧ 1 ≤ m1 ∧ 1 ≤ m2) → (a = b ∧ b = c ∧ G.zero ≺ a) := by
  intro m0 m1 m2 ⟨hm0, hm1, hm2⟩
  have hlt_sub : ∀ x y : α, (x ≺ y) → sgnZero (x ⊟ y) = -1 := by
    intro x y hxy
    have hn : (x ⊟ y) ≺ G.zero := by
      have := add_lt_add_right (⊝ y) hxy
      rw [add_right_neg'] at this; exact this
    exact sgnZero_neg_lt hn
  have hsub_self : ∀ x : α, sgnZero (x ⊟ x) = 0 := fun x => by
    rw [add_right_neg', sgnZero_zero]
  have heq_ab : a = b := by
    rcases G.lt_trichotomy a b with hab | hab | hba
    · rcases G.lt_trichotomy b c with hbc | hbc | hcb
      · have h1 := hlt_sub a c (G.lt_trans hab hbc)
        have h2 := hlt_sub b c hbc
        have h3 := sgnZero_le_one (a ⊞ b)
        omega
      · subst hbc
        have h1 := hlt_sub a b hab
        have h2 := hsub_self b
        have h3 := sgnZero_le_one (a ⊞ b)
        omega
      · have h1 := hlt_sub c b hcb
        have h2 := hlt_sub a b hab
        have h3 := sgnZero_le_one (c ⊞ a)
        omega
    · exact hab
    · rcases G.lt_trichotomy a c with hac | hac | hca
      · have h1 := hlt_sub a c hac
        have h2 := hlt_sub b c (G.lt_trans hba hac)
        have h3 := sgnZero_le_one (a ⊞ b)
        omega
      · subst hac
        have h1 := hsub_self a
        have h2 := hlt_sub b a hba
        have h3 := sgnZero_le_one (a ⊞ b)
        omega
      · have h1 := hlt_sub c a hca
        have h2 := hlt_sub b a hba
        have h3 := sgnZero_le_one (b ⊞ c)
        omega
  have heq_bc : b = c := by
    subst heq_ab
    rcases G.lt_trichotomy a c with hac | hac | hca
    · have h1 := hlt_sub a c hac
      have h2 := hsub_self a
      have h3 := sgnZero_le_one (a ⊞ a)
      omega
    · exact hac
    · have h1 := hlt_sub c a hca
      have h2 := hsub_self a
      have h3 := sgnZero_le_one (a ⊞ c)
      omega
  subst heq_ab heq_bc
  have h00 := hsub_self a
  have hm0' : 1 ≤ sgnZero (a ⊞ a) + sgnZero (a ⊟ a) + sgnZero (a ⊟ a) := hm0
  rw [h00] at hm0'
  have hs : 1 ≤ sgnZero (a ⊞ a) := by omega
  have hpos2 : G.zero ≺ (a ⊞ a) := by
    rcases G.lt_trichotomy G.zero (a ⊞ a) with hp | heq | hn
    · exact hp
    · rw [← heq, sgnZero_zero] at hs; omega
    · rw [sgnZero_neg_lt hn] at hs; omega
  have hpos : G.zero ≺ a := by
    have : onsmul 2 a = (a ⊞ a) := by simp [onsmul, zero_add']
    rw [← this, ← onsmul_zero_arg 2] at hpos2
    exact (onsmul_lt_onsmul_iff 1 G.zero a).mp hpos2
  exact ⟨rfl, rfl, hpos⟩

/-! ### 4. Concrete `Int` Instance & General Corollaries -/

instance : OrderedAbGroup Int where
  zero := 0
  add := (· + ·)
  neg := (- ·)
  lt := (· < ·)
  add_comm := Int.add_comm
  add_assoc := Int.add_assoc
  zero_add := Int.zero_add
  add_left_neg := Int.add_left_neg
  lt_irrefl := Int.lt_irrefl
  lt_trans := Int.lt_trans
  lt_trichotomy := Int.lt_trichotomy
  add_lt_add_left := fun a h => Int.add_lt_add_left h a

theorem int_no_grand_sp_ge_4 (n : Nat) (w : Nat → Nat → Int) (hn : 4 ≤ n) :
    ¬ (∀ c ∈ allBools n, isNonConst c → 1 ≤ grandBipartMargin (α := Int) n w c) :=
  no_grand_sp_ge_4 (α := Int) n w hn

end OAG
end MfhgCeiling

#print axioms MfhgCeiling.grandBipartMargin_sum_invariant
#print axioms MfhgCeiling.no_grand_sp_ge_4
#print axioms MfhgCeiling.induced_block_ceiling_le_3
#print axioms MfhgCeiling.sym3_grand_sp_iff_uniform_pos
#print axioms MfhgCeiling.int_no_grand_sp_ge_4

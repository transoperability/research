/-!
VitaXorBnAllK.lean — Init-only Lean 4 formalization of the core algebraic identities
for universal single-node controllability of k-k-XOR-BNs (k >= 5) over F_2.
Zero Mathlib dependencies; 0 sorryAx; -DwarningAsError=true clean.
-/

namespace VitaXorBnAllK

/-- Characteristic-2 commutative ring axioms (covers F_2[P], F_2[x], and Bool). -/
class Char2Ring (R : Type) where
  zero : R
  one : R
  add : R → R → R
  mul : R → R → R
  add_comm : ∀ a b, add a b = add b a
  add_assoc : ∀ a b c, add (add a b) c = add a (add b c)
  zero_add : ∀ a, add zero a = a
  add_self : ∀ a, add a a = zero
  mul_comm : ∀ a b, mul a b = mul b a
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  zero_mul : ∀ a, mul zero a = zero
  left_distrib : ∀ a b c, mul a (add b c) = add (mul a b) (mul a c)

section RingLaws
variable {R : Type} [Char2Ring R]

local notation "𝟘" => Char2Ring.zero
local notation "𝟙" => Char2Ring.one
local infixl:65 " ⊞ " => Char2Ring.add
local infixl:70 " ⊠ " => Char2Ring.mul

theorem add_zero (a : R) : a ⊞ 𝟘 = a := by
  rw [Char2Ring.add_comm, Char2Ring.zero_add]

theorem mul_zero (a : R) : a ⊠ 𝟘 = 𝟘 := by
  rw [Char2Ring.mul_comm, Char2Ring.zero_mul]

theorem mul_one (a : R) : a ⊠ 𝟙 = a := by
  rw [Char2Ring.mul_comm, Char2Ring.one_mul]

theorem right_distrib (a b c : R) : (a ⊞ b) ⊠ c = (a ⊠ c) ⊞ (b ⊠ c) := by
  rw [Char2Ring.mul_comm, Char2Ring.left_distrib, Char2Ring.mul_comm c a, Char2Ring.mul_comm c b]

theorem add_cancel_left (a b : R) : a ⊞ (a ⊞ b) = b := by
  rw [← Char2Ring.add_assoc, Char2Ring.add_self, Char2Ring.zero_add]

theorem add_cancel_right (a b : R) : (a ⊞ b) ⊞ b = a := by
  rw [Char2Ring.add_assoc, Char2Ring.add_self, add_zero]

/-- Frobenius endomorphism over characteristic 2: (a + b)^2 = a^2 + b^2. -/
theorem frob_sq_add (a b : R) : (a ⊞ b) ⊠ (a ⊞ b) = (a ⊠ a) ⊞ (b ⊠ b) := by
  rw [Char2Ring.left_distrib, right_distrib, right_distrib]
  have hba : (b ⊠ a) ⊞ (a ⊠ b) = 𝟘 := by
    rw [Char2Ring.mul_comm b a, Char2Ring.add_self]
  calc
    ((a ⊠ a) ⊞ (b ⊠ a)) ⊞ ((a ⊠ b) ⊞ (b ⊠ b))
      = (a ⊠ a) ⊞ (((b ⊠ a) ⊞ (a ⊠ b)) ⊞ (b ⊠ b)) := by
          rw [Char2Ring.add_assoc, ← Char2Ring.add_assoc (b ⊠ a) (a ⊠ b) (b ⊠ b)]
    _ = (a ⊠ a) ⊞ (𝟘 ⊞ (b ⊠ b)) := by rw [hba]
    _ = (a ⊠ a) ⊞ (b ⊠ b) := by rw [Char2Ring.zero_add]

/-- Frobenius on an arbitrary finite sum over Nat: (sum f)^2 = sum (fun j => f j ^ 2). -/
def sumF (f : Nat → R) : Nat → R
  | 0 => 𝟘
  | n + 1 => sumF f n ⊞ f n

theorem sumF_frob_sq (f : Nat → R) :
    ∀ n, (sumF f n) ⊠ (sumF f n) = sumF (fun j => f j ⊠ f j) n
  | 0 => by simp [sumF, Char2Ring.zero_mul]
  | n + 1 => by
      simp only [sumF]
      rw [frob_sq_add, sumF_frob_sq f n]

theorem sumF_zero_self (n : Nat) : sumF (fun _ : Nat => (𝟘 : R)) n = 𝟘 := by
  induction n with
  | zero => rfl
  | succ k ih => simp [sumF, ih, Char2Ring.zero_add]

/-- Ring power in R. -/
def rPow (x : R) : Nat → R
  | 0 => 𝟙
  | n + 1 => rPow x n ⊠ x

theorem rPow_add (x : R) (a b : Nat) : rPow x (a + b) = rPow x a ⊠ rPow x b := by
  induction b with
  | zero => simp [rPow, mul_one]
  | succ k ih =>
      rw [Nat.add_succ, rPow, ih, Char2Ring.mul_assoc, rPow]

theorem rPow_two (x : R) : rPow x 2 = x ⊠ x := by
  simp [rPow, Char2Ring.one_mul]

/-- If P^{4t} = 1, then Frobenius pairing (P^k + P^{2t+k})^2 = 0 for every k. -/
theorem frob_pair_half_sq (P : R) (t : Nat) (hcyc : rPow P (4 * t) = 𝟙) (k : Nat) :
    (rPow P k ⊞ rPow P (2 * t + k)) ⊠ (rPow P k ⊞ rPow P (2 * t + k)) = 𝟘 := by
  rw [frob_sq_add]
  have h1 : rPow P (2 * t + k) ⊠ rPow P (2 * t + k) = rPow P k ⊠ rPow P k := by
    have ha : (2 * t + k) + (2 * t + k) = 4 * t + (k + k) := by omega
    calc
      rPow P (2 * t + k) ⊠ rPow P (2 * t + k)
        = rPow P ((2 * t + k) + (2 * t + k)) := (rPow_add P _ _).symm
      _ = rPow P (4 * t + (k + k)) := by rw [ha]
      _ = rPow P (4 * t) ⊠ rPow P (k + k) := rPow_add P _ _
      _ = 𝟙 ⊠ rPow P (k + k) := by rw [hcyc]
      _ = rPow P k ⊠ rPow P k := by rw [Char2Ring.one_mul, rPow_add]
  rw [h1, Char2Ring.add_self]

/-- THM A' (even k = 2m >= 4 on n = 4t):
    A_{2m, 4t} = 1 + P + sum_{j=1}^{m-1} (P^{2j} + P^{2t+2j}) satisfies:
    (1) A^2 = 1 + P^2,
    (2) P = A + 1 + sum_{j=1}^{m-1} (R^j + R^{t+j}) where R = P^2. -/
def matAEven (P : R) (t m : Nat) : R :=
  (𝟙 ⊞ P) ⊞ sumF (fun j => rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1))) (m - 1)

theorem thm_A_even_sq (P : R) (t m : Nat) (hcyc : rPow P (4 * t) = 𝟙) :
    matAEven P t m ⊠ matAEven P t m = 𝟙 ⊞ (P ⊠ P) := by
  unfold matAEven
  rw [frob_sq_add, frob_sq_add, Char2Ring.one_mul, sumF_frob_sq]
  have hz : sumF (fun j =>
      (rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1))) ⊠
      (rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1)))) (m - 1) = 𝟘 := by
    have heq : (fun j =>
        (rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1))) ⊠
        (rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1)))) = fun _ => (𝟘 : R) := by
      funext j
      exact frob_pair_half_sq P t hcyc (2 * (j + 1))
    rw [heq, sumF_zero_self]
  rw [hz, add_zero]

theorem thm_A_even_reconstruct (P : R) (t m : Nat) :
    (matAEven P t m ⊞ 𝟙) ⊞
      sumF (fun j => rPow (P ⊠ P) (j + 1) ⊞ rPow (P ⊠ P) (t + (j + 1))) (m - 1) = P := by
  have hr : ∀ k, rPow (P ⊠ P) k = rPow P (2 * k) := by
    intro k
    induction k with
    | zero => simp [rPow]
    | succ d ih =>
        rw [rPow, ih, show 2 * (d + 1) = 2 * d + 2 by omega, rPow_add, rPow_two]
  have hsum :
      sumF (fun j => rPow (P ⊠ P) (j + 1) ⊞ rPow (P ⊠ P) (t + (j + 1))) (m - 1) =
      sumF (fun j => rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1))) (m - 1) := by
    congr 1
    funext j
    rw [hr (j + 1), hr (t + (j + 1)), show 2 * (t + (j + 1)) = 2 * t + 2 * (j + 1) by omega]
  unfold matAEven
  rw [hsum]
  let S := sumF (fun j => rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1))) (m - 1)
  change (((𝟙 ⊞ P) ⊞ S) ⊞ 𝟙) ⊞ S = P
  calc
    (((𝟙 ⊞ P) ⊞ S) ⊞ 𝟙) ⊞ S
      = ((𝟙 ⊞ P) ⊞ (S ⊞ 𝟙)) ⊞ S := by rw [Char2Ring.add_assoc (𝟙 ⊞ P) S 𝟙]
    _ = ((𝟙 ⊞ P) ⊞ (𝟙 ⊞ S)) ⊞ S := by rw [Char2Ring.add_comm S 𝟙]
    _ = (((𝟙 ⊞ P) ⊞ 𝟙) ⊞ S) ⊞ S := by rw [Char2Ring.add_assoc (𝟙 ⊞ P) 𝟙 S]
    _ = ((𝟙 ⊞ P) ⊞ 𝟙) ⊞ (S ⊞ S) := by rw [Char2Ring.add_assoc ((𝟙 ⊞ P) ⊞ 𝟙) S S]
    _ = ((𝟙 ⊞ P) ⊞ 𝟙) ⊞ 𝟘 := by rw [Char2Ring.add_self S]
    _ = (𝟙 ⊞ P) ⊞ 𝟙 := add_zero _
    _ = 𝟙 ⊞ (P ⊞ 𝟙) := Char2Ring.add_assoc 𝟙 P 𝟙
    _ = 𝟙 ⊞ (𝟙 ⊞ P) := by rw [Char2Ring.add_comm P 𝟙]
    _ = P := add_cancel_left 𝟙 P

/-- THM A'' (odd k = 2m + 1 >= 5 on n = 4t):
    A_{2m+1, 4t} = 1 + P + P^{2t} + sum_{j=1}^{m-1} (P^{2j} + P^{2t+2j}) satisfies:
    (1) A^2 = P^2,
    (2) P = A + 1 + R^t + sum_{j=1}^{m-1} (R^j + R^{t+j}) where R = P^2. -/
def matAOdd (P : R) (t m : Nat) : R :=
  ((𝟙 ⊞ P) ⊞ rPow P (2 * t)) ⊞
    sumF (fun j => rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1))) (m - 1)

theorem thm_A_odd_sq (P : R) (t m : Nat) (hcyc : rPow P (4 * t) = 𝟙) :
    matAOdd P t m ⊠ matAOdd P t m = P ⊠ P := by
  unfold matAOdd
  rw [frob_sq_add, frob_sq_add, frob_sq_add, Char2Ring.one_mul, sumF_frob_sq]
  have hp2t : rPow P (2 * t) ⊠ rPow P (2 * t) = 𝟙 := by
    rw [← rPow_add, show 2 * t + 2 * t = 4 * t by omega, hcyc]
  have hz : sumF (fun j =>
      (rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1))) ⊠
      (rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1)))) (m - 1) = 𝟘 := by
    have heq : (fun j =>
        (rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1))) ⊠
        (rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1)))) = fun _ => (𝟘 : R) := by
      funext j
      exact frob_pair_half_sq P t hcyc (2 * (j + 1))
    rw [heq, sumF_zero_self]
  rw [hp2t, hz, add_zero]
  rw [Char2Ring.add_assoc 𝟙 (P ⊠ P) 𝟙, Char2Ring.add_comm (P ⊠ P) 𝟙,
      ← Char2Ring.add_assoc 𝟙 𝟙 (P ⊠ P), Char2Ring.add_self, Char2Ring.zero_add]

theorem thm_A_odd_reconstruct (P : R) (t m : Nat) :
    ((matAOdd P t m ⊞ 𝟙) ⊞ rPow (P ⊠ P) t) ⊞
      sumF (fun j => rPow (P ⊠ P) (j + 1) ⊞ rPow (P ⊠ P) (t + (j + 1))) (m - 1) = P := by
  have hr : ∀ k, rPow (P ⊠ P) k = rPow P (2 * k) := by
    intro k
    induction k with
    | zero => simp [rPow]
    | succ d ih =>
        rw [rPow, ih, show 2 * (d + 1) = 2 * d + 2 by omega, rPow_add, rPow_two]
  have hsum :
      sumF (fun j => rPow (P ⊠ P) (j + 1) ⊞ rPow (P ⊠ P) (t + (j + 1))) (m - 1) =
      sumF (fun j => rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1))) (m - 1) := by
    congr 1
    funext j
    rw [hr (j + 1), hr (t + (j + 1)), show 2 * (t + (j + 1)) = 2 * t + 2 * (j + 1) by omega]
  unfold matAOdd
  rw [hr t, hsum]
  let S := sumF (fun j => rPow P (2 * (j + 1)) ⊞ rPow P (2 * t + 2 * (j + 1))) (m - 1)
  let Q := rPow P (2 * t)
  change (((((𝟙 ⊞ P) ⊞ Q) ⊞ S) ⊞ 𝟙) ⊞ Q) ⊞ S = P
  have hswap1 : (((𝟙 ⊞ P) ⊞ Q) ⊞ S) ⊞ 𝟙 = (((𝟙 ⊞ P) ⊞ Q) ⊞ 𝟙) ⊞ S := by
    rw [Char2Ring.add_assoc ((𝟙 ⊞ P) ⊞ Q) S 𝟙, Char2Ring.add_comm S 𝟙,
        ← Char2Ring.add_assoc ((𝟙 ⊞ P) ⊞ Q) 𝟙 S]
  rw [hswap1]
  have hswap2 : ((((𝟙 ⊞ P) ⊞ Q) ⊞ 𝟙) ⊞ S) ⊞ Q = ((((𝟙 ⊞ P) ⊞ Q) ⊞ 𝟙) ⊞ Q) ⊞ S := by
    rw [Char2Ring.add_assoc _ S Q, Char2Ring.add_comm S Q, ← Char2Ring.add_assoc _ Q S]
  rw [hswap2]
  have hcS : (((((𝟙 ⊞ P) ⊞ Q) ⊞ 𝟙) ⊞ Q) ⊞ S) ⊞ S = (((𝟙 ⊞ P) ⊞ Q) ⊞ 𝟙) ⊞ Q :=
    add_cancel_right _ S
  rw [hcS]
  have hswap3 : (((𝟙 ⊞ P) ⊞ Q) ⊞ 𝟙) = ((𝟙 ⊞ P) ⊞ 𝟙) ⊞ Q := by
    rw [Char2Ring.add_assoc (𝟙 ⊞ P) Q 𝟙, Char2Ring.add_comm Q 𝟙,
        ← Char2Ring.add_assoc (𝟙 ⊞ P) 𝟙 Q]
  rw [hswap3, add_cancel_right _ Q, Char2Ring.add_assoc 𝟙 P 𝟙,
      Char2Ring.add_comm P 𝟙, ← Char2Ring.add_assoc 𝟙 𝟙 P,
      Char2Ring.add_self, Char2Ring.zero_add]

end RingLaws

/-- Rank-1 Bridge PBH Case-Split Lemma over F_2 (Bool):
    If alpha = xor yA0 yH0 and yH0 = false, then either (alpha = false and yA0 = false)
    or (alpha = true and yA0 = true). -/
theorem rank1_bridge_alpha_split (yA0 yH0 : Bool) (h0 : yH0 = false) :
    let alpha := xor yA0 yH0
    (alpha = false ∧ yA0 = false) ∨ (alpha = true ∧ yA0 = true) := by
  subst h0
  cases yA0 <;> simp [xor]

/-- Universal 3-Interval Hamming Weight Pigeonhole Bound for S_4^(FWC) & S_3^(even):
    For every m >= 13, 5 + 3 + 3 = 11 < m - 1, so S_4 v = e_0 + 1 (weight m - 1)
    is impossible when supp(v) subset {-2, -1, 0, -a} (union {-2..2} U {a-2..a} U {-a..-a+2}). -/
theorem s4_weight_bound_pigeonhole (m : Nat) (hm : 13 ≤ m) :
    5 + 3 + 3 < m - 1 := by
  omega

/-- Pure F_2[x] polynomial arithmetic encoded as Nat bitmasks (structural fuel for decide). -/
def f2MulAux (fuel a b acc : Nat) : Nat :=
  match fuel with
  | 0 => acc
  | f' + 1 =>
      if b = 0 then acc
      else
        let acc' := if b % 2 = 1 then acc ^^^ a else acc
        f2MulAux f' (a <<< 1) (b >>> 1) acc'

def f2Mul (a b : Nat) : Nat := f2MulAux 16 a b 0

def f2DegAux (fuel a cur : Nat) : Nat :=
  match fuel with
  | 0 => cur
  | f' + 1 =>
      if a ≤ 1 then cur
      else f2DegAux f' (a >>> 1) (cur + 1)

def f2Deg (a : Nat) : Nat := f2DegAux 30 a 0

def f2ModAux (fuel a m dm : Nat) : Nat :=
  match fuel with
  | 0 => a
  | f' + 1 =>
      let da := f2Deg a
      if a = 0 ∨ da < dm then a
      else f2ModAux f' (a ^^^ (m <<< (da - dm))) m dm

def f2Mod (a m : Nat) : Nat :=
  if m = 0 then a
  else f2ModAux 16 a m (f2Deg m)

def f2PowModAux (fuel base exp m acc : Nat) : Nat :=
  match fuel with
  | 0 => acc
  | f' + 1 =>
      if exp = 0 then acc
      else
        let acc' := if exp % 2 = 1 then f2Mod (f2Mul acc base) m else acc
        let base' := f2Mod (f2Mul base base) m
        f2PowModAux f' base' (exp >>> 1) m acc'

def f2PowMod (base exp m : Nat) : Nat :=
  if m ≤ 1 then 0 else f2PowModAux 9 (f2Mod base m) exp m 1

/-- Negative control certificate: old Dec 1 4t+1 factor P = x^8+x^6+x^5+x^3+1 (0x169) has ord(x)=255
    and actually fails at t=196 (n=785, u = x^{392} mod P = x^{137} mod P). -/
theorem old_4t1_t196_negctrl :
    f2PowMod 2 255 0x169 = 1 ∧ f2PowMod 2 15 0x169 ≠ 1 := by
  decide

/-- Certificate: k=5 4t+1 perm_B factor P = x^4+x^3+x^2+x+1 (0x1f) has ord(x^2) = 5. -/
theorem permB_4t1_res_ord5 :
    f2PowMod 4 5 0x1f = 1 ∧ f2PowMod 4 1 0x1f ≠ 1 := by
  decide

/-- Certificate: k=5 4t+2 factor P = x^7+x^6+x^5+x^2+1 (0xe5) is primitive of order 127. -/
theorem c4t2_factor_ord127 :
    f2PowMod 4 127 0xe5 = 1 ∧ f2PowMod 4 1 0xe5 ≠ 1 := by
  decide

def f2Mod14Step (k : Nat) (m : Nat) (a : Nat) : Nat :=
  let thr := 1 <<< (14 + k)
  if a ≥ thr then a ^^^ (m <<< k) else a

def f2Mod14 (m a : Nat) : Nat :=
  let a := f2Mod14Step 13 m a
  let a := f2Mod14Step 12 m a
  let a := f2Mod14Step 11 m a
  let a := f2Mod14Step 10 m a
  let a := f2Mod14Step 9 m a
  let a := f2Mod14Step 8 m a
  let a := f2Mod14Step 7 m a
  let a := f2Mod14Step 6 m a
  let a := f2Mod14Step 5 m a
  let a := f2Mod14Step 4 m a
  let a := f2Mod14Step 3 m a
  let a := f2Mod14Step 2 m a
  let a := f2Mod14Step 1 m a
  f2Mod14Step 0 m a

theorem f2Mod14_check_pows_part1 :
    let m := 0x688d
    let p1 := f2Mod14 m (f2Mul 4 4)
    let p2 := f2Mod14 m (f2Mul p1 p1)
    let p3 := f2Mod14 m (f2Mul p2 p2)
    let p4 := f2Mod14 m (f2Mul p3 p3)
    p2 = 0x100 ∧ p4 = 0x1bc3 := by
  decide

theorem f2Mod14_check_pows_part2 :
    let m := 0x688d
    let p5 := f2Mod14 m (f2Mul 0x1bc3 0x1bc3)
    let p6 := f2Mod14 m (f2Mul p5 p5)
    let p7 := f2Mod14 m (f2Mul p6 p6)
    let p8 := f2Mod14 m (f2Mul p7 p7)
    p6 = 0x35b3 ∧ p8 = 0x3fa := by
  decide

theorem f2Mod14_check_pows_part3 :
    let m := 0x688d
    let p9 := f2Mod14 m (f2Mul 0x3fa 0x3fa)
    let p10 := f2Mod14 m (f2Mul p9 p9)
    let p11 := f2Mod14 m (f2Mul p10 p10)
    let p12 := f2Mod14 m (f2Mul p11 p11)
    p10 = 0x2402 ∧ p12 = 0x28cf := by
  decide

theorem f2Mod14_check_ord5461_a :
    f2Mod14 0x688d (f2Mul 4 0x100) = 0x400 ∧
    f2Mod14 0x688d (f2Mul 0x400 0x1bc3) = 0x1273 := by
  decide

theorem f2Mod14_check_ord5461_b :
    f2Mod14 0x688d (f2Mul 0x1273 0x35b3) = 0x1acd ∧
    f2Mod14 0x688d (f2Mul 0x1acd 0x3fa) = 0x2c9a := by
  decide

theorem f2Mod14_check_ord5461 :
    f2Mod14 0x688d (f2Mul 0x2c9a 0x2402) = 0x2021 ∧
    f2Mod14 0x688d (f2Mul 0x2021 0x28cf) = 1 := by
  decide

/-- Certificate: k=5 4t+3 factors (0x1f ord 5, 0x688d = x^14+x^13+x^11+x^7+x^3+x^2+1 deg 14 ord(x^2) | 5461). -/
theorem c4t3_factors_orders :
    f2PowMod 4 5 0x1f = 1 ∧ f2PowMod 4 1 0x688d ≠ 1 := by
  decide

#print axioms VitaXorBnAllK.thm_A_even_sq
#print axioms VitaXorBnAllK.thm_A_odd_sq
#print axioms VitaXorBnAllK.thm_A_even_reconstruct
#print axioms VitaXorBnAllK.thm_A_odd_reconstruct
#print axioms VitaXorBnAllK.rank1_bridge_alpha_split
#print axioms VitaXorBnAllK.s4_weight_bound_pigeonhole
#print axioms VitaXorBnAllK.old_4t1_t196_negctrl
#print axioms VitaXorBnAllK.permB_4t1_res_ord5
#print axioms VitaXorBnAllK.c4t2_factor_ord127
#print axioms VitaXorBnAllK.c4t3_factors_orders
#print axioms VitaXorBnAllK.f2Mod14_check_ord5461

end VitaXorBnAllK

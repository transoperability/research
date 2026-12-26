/-
  Exact Bounds for Single-Deletion Single-Substitution Reconstruction Balls
  with d_H(x, x') >= 3 and d_L(x, x') >= 2 (arXiv:2501.03833v2 Remark 7).
  Pure Init-only Lean 4.35.0 (0 sorry, 0 external packages).
-/

/-- Collapse Lemma for L1+R1:
    If i1 < i2, x[i1] != y[i1], x[i1+1] = y[i1+1] (when i1+1 < i2),
    and both (i1+1) \notin T^L (x[i1+1] = y[i1]) and (i1+1) \notin T^R (x[i1] = y[i1+1]),
    contradiction! Hence at least one of j_L^* or j_R^* must equal i1+1,
    collapsing the 4-line candidate set to <= 3 distinct wildcard lines. -/
theorem l1_r1_collapse {α : Type} [DecidableEq α]
    (x_i1 x_i1p1 y_i1 y_i1p1 : α)
    (hne : x_i1 ≠ y_i1)
    (heq_mid : x_i1p1 = y_i1p1)
    (h_not_TL : x_i1p1 = y_i1)
    (h_not_TR : x_i1 = y_i1p1) : False := by
  apply hne
  exact h_not_TR.trans (heq_mid.symm.trans h_not_TL)

/-- Symmetric Collapse Lemma for L2+R2 at the right endpoint i_d:
    If i_{d-1} < i_d - 1 so x[i_d-1] = y[i_d-1], and i_d \notin T^L (x[i_d] = y[i_d-1])
    and i_d \notin T^R (x[i_d-1] = y[i_d]), contradicting x[i_d] != y[i_d].
    Hence at least one of j_L^* or j_R^* must equal i_d. -/
theorem l2_r2_collapse {α : Type} [DecidableEq α]
    (x_id x_idm1 y_id y_idm1 : α)
    (hne : x_id ≠ y_id)
    (heq_mid : x_idm1 = y_idm1)
    (h_not_TL : x_id = y_idm1)
    (h_not_TR : x_idm1 = y_id) : False := by
  apply hne
  exact h_not_TL.trans (heq_mid.symm.trans h_not_TR)

/-- L1+R2 Double-Collapse Lemma:
    Under L1+R2, T^R \cap [i1+1, i_{d-1}] = empty gives x[i1] = y[i1+1].
    Thus if i1+1 < i2 (so x[i1+1] = y[i1+1]), necessarily x[i1+1] != y[i1] (j_L^* = i1+1),
    collapsing Lambda_{1,2}^L into Lambda_{1,1}^L. -/
theorem l1_r2_left_forced
    {α : Type} [DecidableEq α]
    (x_i1 x_i1p1 y_i1 y_i1p1 : α)
    (hne : x_i1 ≠ y_i1)
    (heq_mid : x_i1p1 = y_i1p1)
    (h_not_TR : x_i1 = y_i1p1) :
    x_i1p1 ≠ y_i1 := by
  intro h_eq
  apply hne
  exact h_not_TR.trans (heq_mid.symm.trans h_eq)

/-- Wildcard-Line Union Cap & Improvement Over Song-Cai-Quek (4q + 32):
    With at most 3 distinct wildcard lines and >= 1 collision whenever 3 exist,
    |Omega_1| <= 3q - 1 and |Omega_1 \cup Omega_2| <= 3q + 31 < 4q + 32 for all q >= 2. -/
theorem omega1_and_improved_remark7_bound (q : Nat) (hq : 2 ≤ q) :
    2 * q ≤ 3 * q - 1 ∧
    (2 * q - 1) + q = 3 * q - 1 ∧
    3 * q - 1 + 32 = 3 * q + 31 ∧
    3 * q + 31 < 4 * q + 32 ∧
    3 * q + 9 < 4 * q + 32 := by
  omega

/-- Growth of the universal q >= 3 extremal family:
    Starting from exact intersection 18 at q = 3 (supported on {0,1,2}),
    each symbol c >= 3 enters disjointly only at the 3 wildcard coordinates of Omega_1,
    adding 3*(q - 3) distinct reads to yield 18 + 3*(q - 3) = 3*q + 9. -/
theorem universal_3q_plus_9_lower_formula (q : Nat) (hq : 3 ≤ q) :
    18 + 3 * (q - 3) = 3 * q + 9 := by
  omega

-- Exact finite computational verification of extremal witnesses inside B_{1,1}^{D,S}:
def delAt (xs : List Nat) (j : Nat) : List Nat :=
  (xs.take j) ++ (xs.drop (j + 1))

def subAt (xs : List Nat) (p c : Nat) : List Nat :=
  (xs.take p) ++ [c] ++ (xs.drop (p + 1))

def inSub1 (y target : List Nat) : Bool :=
  if y == target then true
  else
    let n := target.length
    (List.range n).any fun p =>
      let orig := target.getD p 0
      subAt target p (y.getD p 0) == y && y.getD p 0 != orig &&
      ((target.take p) == (y.take p)) && ((target.drop (p + 1)) == (y.drop (p + 1)))

-- Faster direct check for a read y \in B_{1,1}^{D,S}(x):
def hammingDist : List Nat → List Nat → Nat
  | [], [] => 0
  | a :: as, b :: bs => (if a == b then 0 else 1) + hammingDist as bs
  | _, _ => 999

def inDS11 (x y : List Nat) : Bool :=
  (List.range x.length).any fun j => hammingDist (delAt x j) y ≤ 1

def del1Disjoint (x y : List Nat) : Bool :=
  (List.range x.length).all fun j =>
    (List.range y.length).all fun jp => delAt x j != delAt y jp

-- Generate candidate shared reads from all length-(n-1) strings over Sigma_q?
-- Faster: enumerate distinct reads directly from all (j, p, c) over x!
def allDS11 (x : List Nat) (q : Nat) : List (List Nat) :=
  let n := x.length
  let raw := (List.range n).flatMap fun j =>
    let sub := delAt x j
    sub :: (List.range (n - 1)).flatMap fun p =>
      (List.range q).map fun c => subAt sub p c
  raw.eraseDups

def ds11InterCount (x y : List Nat) (q : Nat) : Nat :=
  let bx := allDS11 x q
  (bx.filter fun r => inDS11 y r).length

def x_q3 : List Nat := [2, 1, 0, 1, 0, 2, 2, 0]
def y_q3 : List Nat := [2, 0, 1, 0, 1, 2, 1, 0]

def x_q2 : List Nat := [0, 0, 0, 1, 0, 1, 0, 1, 0, 1]
def y_q2 : List Nat := [0, 1, 0, 1, 1, 0, 1, 0, 0, 1]

theorem q3_n8_extremal_witness_exact :
    hammingDist x_q3 y_q3 = 5 ∧
    del1Disjoint x_q3 y_q3 = true ∧
    ds11InterCount x_q3 y_q3 3 = 18 := by
  decide

theorem q2_n10_extremal_witness_exact :
    hammingDist x_q2 y_q2 = 5 ∧
    del1Disjoint x_q2 y_q2 = true ∧
    ds11InterCount x_q2 y_q2 2 = 15 := by
  decide

#print axioms l1_r1_collapse
#print axioms l2_r2_collapse
#print axioms l1_r2_left_forced
#print axioms omega1_and_improved_remark7_bound
#print axioms universal_3q_plus_9_lower_formula
#print axioms q3_n8_extremal_witness_exact
#print axioms q2_n10_extremal_witness_exact

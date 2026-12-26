/- Lean checks component arithmetic, the finite recurrence and its upper bound
   on every component list in range. The reduction from a circuit to that list
   is the hand proof in the paper. The matrix data are checked separately. -/

namespace AesMixColGlobalLB55

-- Maximum outputs produced by a single tree component of size c >= 1 under:
--   * t2 <= 1
--   * if c = 1 then t1 + t2 <= 1
--   * if c >= 2 and t2 = 0 and t1 <= 1 then t1 <= 1
--   * if c >= 2 and t2 = 0 and t1 >= 2 then 2 * t1 + 1 <= c  (dist(T1, T1) >= 4)
--   * if c >= 2 and t2 = 1 and t1 >= 1 then 2 * t1 + 3 <= c  (dist(T1, T2) >= 4)
def maxCompOut (c : Nat) : Nat :=
  if c = 0 then 0
  else if c = 1 then 1
  else if c = 2 then 2
  else if c = 3 then 3
  else if c = 4 then 4
  else (c - 1) + (c - 1) / 2

theorem comp_bound_t2_0 (c t1 : Nat) (hc : c ≥ 1)
    (hpack : if c = 1 then t1 ≤ 1 else if t1 ≥ 2 then 2 * t1 + 1 ≤ c else t1 ≤ 1) :
    (c - 1) + t1 ≤ maxCompOut c := by
  match c, hc, hpack with
  | 1, _, h => simp [maxCompOut] at h ⊢; first | omega | (by_cases ht : 1 ≤ t1 <;> simp_all <;> omega)
  | 2, _, h => simp [maxCompOut] at h ⊢; first | omega | (split at h <;> omega) | (by_cases ht : 1 ≤ t1 <;> simp_all <;> omega)
  | 3, _, h => simp [maxCompOut] at h ⊢; first | omega | (split at h <;> omega) | (by_cases ht : 1 ≤ t1 <;> simp_all <;> omega)
  | 4, _, h => simp [maxCompOut] at h ⊢; first | omega | (split at h <;> omega) | (by_cases ht : 1 ≤ t1 <;> simp_all <;> omega)
  | c + 5, _, h => simp [maxCompOut] at h ⊢; first | omega | (split at h <;> omega) | (by_cases ht : 1 ≤ t1 <;> simp_all <;> omega)

theorem comp_bound_t2_1 (c t1 : Nat) (hc : c ≥ 1)
    (hpack : if c = 1 then t1 = 0 else if t1 ≥ 1 then 2 * t1 + 3 ≤ c else True) :
    (c - 1) + t1 + 1 ≤ maxCompOut c := by
  match c, hc, hpack with
  | 1, _, h => simp [maxCompOut] at h ⊢; first | omega | (by_cases ht : 1 ≤ t1 <;> simp_all <;> omega)
  | 2, _, h => simp [maxCompOut] at h ⊢; first | omega | (split at h <;> omega) | (by_cases ht : 1 ≤ t1 <;> simp_all <;> omega)
  | 3, _, h => simp [maxCompOut] at h ⊢; first | omega | (split at h <;> omega) | (by_cases ht : 1 ≤ t1 <;> simp_all <;> omega)
  | 4, _, h => simp [maxCompOut] at h ⊢; first | omega | (split at h <;> omega) | (by_cases ht : 1 ≤ t1 <;> simp_all <;> omega)
  | c + 5, _, h => simp [maxCompOut] at h ⊢; first | omega | (split at h <;> omega) | (by_cases ht : 1 ≤ t1 <;> simp_all <;> omega)

-- Exact DP over integer partitions of s: max sum of maxCompOut(c_i) over sum c_i = s
def maxList : List Nat → Nat
  | [] => 0
  | x :: xs => max x (maxList xs)

def dpAux : Nat → List Nat
  | 0 => [0]
  | n + 1 =>
    let prev := dpAux n
    let cur := n + 1
    let cands := (List.range cur).map (fun i =>
      let c := i + 1
      let rem := cur - c
      maxCompOut c + (prev.getD rem 0))
    prev ++ [maxList cands]

def dp (s : Nat) : Nat := (dpAux s).getD s 0

theorem dp_22_lt_32 : dp 22 = 31 ∧ dp 22 < 32 := by
  decide

theorem dp_23_ge_32 : dp 23 = 33 ∧ dp 23 ≥ 32 := by
  decide

-- dp s < 32 for every s <= 22 (not only s = 22)
theorem dp_all_le22_lt32 : ∀ s, s ≤ 22 → dp s < 32 := by decide

theorem dp_small_panel : dp 11 = 15 ∧ dp 12 = 16 ∧
    (∀ s, s ≤ 11 → dp s < 16) := by decide

theorem maxCompOut_closed (c : Nat) :
    maxCompOut c = c + (c - 3) / 2 := by
  match c with
  | 0 | 1 | 2 | 3 | 4 => decide
  | c + 5 => simp [maxCompOut] <;> omega

theorem maxCompOut_superadd (a b : Nat) :
    maxCompOut a + maxCompOut b ≤ maxCompOut (a + b) := by
  simp only [maxCompOut_closed]
  by_cases ha : a ≤ 3
  · omega
  · by_cases hb : b ≤ 3 <;> omega

theorem partition_le_comp (sizes : List Nat) :
    (sizes.map maxCompOut).sum ≤ maxCompOut sizes.sum := by
  induction sizes with
  | nil => decide
  | cons c rest ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.le_trans (Nat.add_le_add_left ih _) (maxCompOut_superadd c rest.sum)

theorem aes_gate_bound (sizes : List Nat)
    (hout : 32 ≤ (sizes.map maxCompOut).sum) : 55 ≤ 32 + sizes.sum := by
  have hcap := partition_le_comp sizes
  rw [maxCompOut_closed] at hcap
  omega

theorem small_gate_bound (sizes : List Nat)
    (hout : 16 ≤ (sizes.map maxCompOut).sum) : 28 ≤ 16 + sizes.sum := by
  have hcap := partition_le_comp sizes
  rw [maxCompOut_closed] at hcap
  omega

theorem lb55_arith : 32 + 23 = 55 := by
  decide

end AesMixColGlobalLB55

#print axioms AesMixColGlobalLB55.comp_bound_t2_0
#print axioms AesMixColGlobalLB55.comp_bound_t2_1
#print axioms AesMixColGlobalLB55.dp_22_lt_32
#print axioms AesMixColGlobalLB55.dp_23_ge_32
#print axioms AesMixColGlobalLB55.dp_all_le22_lt32
#print axioms AesMixColGlobalLB55.dp_small_panel
#print axioms AesMixColGlobalLB55.maxCompOut_closed
#print axioms AesMixColGlobalLB55.maxCompOut_superadd
#print axioms AesMixColGlobalLB55.partition_le_comp
#print axioms AesMixColGlobalLB55.aes_gate_bound
#print axioms AesMixColGlobalLB55.small_gate_bound
#print axioms AesMixColGlobalLB55.lb55_arith

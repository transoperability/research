/-
The Case 2a election proof uses these integer and order comparisons.
The paper derives the hypotheses from quotas, coverage and seat transfers.
-/

namespace PartyApprovalCase2a

theorem case2a_reqY_le_one_of_k_le_n (k n cY : Nat)
    (hk : k ≤ n) (hA : k * cY < n) :
    (k * (cY + 1)) / n ≤ 1 := by
  have h1 : k * (cY + 1) = k * cY + k := Nat.mul_succ k cY
  have h2 : k * (cY + 1) < n * Nat.succ 1 := by omega
  exact Nat.lt_succ_iff.mp (Nat.div_lt_of_lt_mul h2)

theorem case2a_small_k_impossible (n k f sumReq sumC cY sumU : Nat)
    (hn : n ≥ 1) (_hk : k ≥ 1)
    (hf_eq : sumReq + f = k)
    (hC : k * sumC ≥ n * sumReq)
    (hY : k * (cY + 1) ≥ n)
    (hU : k * sumU ≥ f * n)
    (hbound : sumC + cY + sumU ≤ n - 1) :
    False := by
  have h1 : k * (sumC + cY + 1 + sumU) ≥ n * sumReq + n + f * n := by
    have hexp : k * (sumC + cY + 1 + sumU) = k * sumC + k * (cY + 1) + k * sumU := by
      simp [Nat.mul_add, Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
    omega
  have h2 : n * sumReq + f * n = n * k := by
    have hfn : f * n = n * f := Nat.mul_comm f n
    rw [hfn, ← Nat.mul_add, hf_eq]
  have h3 : k * (sumC + cY + 1 + sumU) = k * (sumC + cY + sumU) + k := by
    have ha : sumC + cY + 1 + sumU = (sumC + cY + sumU) + 1 := by omega
    rw [ha, Nat.mul_add, Nat.mul_one]
  have h4 : k * (sumC + cY + sumU) ≤ k * (n - 1) := Nat.mul_le_mul_left k hbound
  have h5 : k * (n - 1) + k = k * n := by
    have hnp : (n - 1) + 1 = n := by omega
    calc k * (n - 1) + k = k * ((n - 1) + 1) := by rw [Nat.mul_add, Nat.mul_one]
    _ = k * n := by rw [hnp]
  have h6 : k * n = n * k := Nat.mul_comm k n
  omega

theorem case2a_large_k_seat_budget (n k sumReq qY sumC cY extra : Nat)
    (hn : n ≥ 1) (hkn : n ≤ k)
    (hC : n * sumReq ≤ k * sumC)
    (hY : n * qY ≤ k * (cY + 1))
    (hTot : sumC + (cY + 1) + extra ≤ n) :
    sumReq + qY + extra ≤ k := by
  have hEx : n * extra ≤ k * extra := Nat.mul_le_mul_right extra hkn
  have hSum : n * (sumReq + qY + extra) ≤ k * (sumC + (cY + 1) + extra) := by
    have hl : n * (sumReq + qY + extra) = n * sumReq + n * qY + n * extra := by
      simp [Nat.mul_add, Nat.add_assoc]
    have hr : k * (sumC + (cY + 1) + extra) = k * sumC + k * (cY + 1) + k * extra := by
      simp [Nat.mul_add, Nat.add_assoc]
    omega
  have hBound : k * (sumC + (cY + 1) + extra) ≤ k * n := Nat.mul_le_mul_left k hTot
  have hkn_comm : k * n = n * k := Nat.mul_comm k n
  have hFin : n * (sumReq + qY + extra) ≤ n * k := by omega
  exact Nat.le_of_mul_le_mul_left hFin hn

theorem case2a_strict_transfer_impossible
    (oldWinner oldNewWinner newWinner transferred : Nat)
    (hPreserve : newWinner = oldNewWinner)
    (hOriginal : oldNewWinner ≤ oldWinner)
    (hFeasible : transferred ≤ newWinner)
    (hStrict : oldWinner < transferred) : False := by
  omega

#print axioms case2a_reqY_le_one_of_k_le_n
#print axioms case2a_small_k_impossible
#print axioms case2a_large_k_seat_budget
#print axioms case2a_strict_transfer_impossible

end PartyApprovalCase2a

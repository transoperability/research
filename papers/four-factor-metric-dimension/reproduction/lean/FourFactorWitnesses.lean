set_option maxRecDepth 1000000
set_option maxHeartbeats 0
/-
  Upper-bound witnesses for 4-peg static black-peg Mastermind (metric dimension of mixed Hamming graphs),
  checked by the Lean kernel (`decide`, no axioms). resolvesB dims Q = true iff all secrets get pairwise distinct score vectors
  (each vector packed into one Nat in base 5).
-/
def scoreK (q s : Nat × Nat × Nat × Nat) : Nat := (if q.1 = s.1 then 1 else 0) + (if q.2.1 = s.2.1 then 1 else 0) + (if q.2.2.1 = s.2.2.1 then 1 else 0) + (if q.2.2.2 = s.2.2.2 then 1 else 0)
def packK (Q : List (Nat × Nat × Nat × Nat)) (s : Nat × Nat × Nat × Nat) : Nat := Q.foldl (fun acc q => acc * 5 + scoreK q s) 0
def secretsK (n0 n1 n2 n3 : Nat) : List (Nat × Nat × Nat × Nat) := (List.range n0).flatMap fun x => (List.range n1).flatMap fun y => (List.range n2).flatMap fun z => (List.range n3).map fun w => (x, y, z, w)
def nodupB : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && nodupB xs
def resolvesB (n0 n1 n2 n3 : Nat) (Q : List (Nat × Nat × Nat × Nat)) : Bool :=
  Q.all (fun q => q.1 < n0 && q.2.1 < n1 && q.2.2.1 < n2 && q.2.2.2 < n3) &&
  nodupB ((secretsK n0 n1 n2 n3).map (packK Q))

/-- 5 questions resolve the lock (2, 3, 4, 5): value ≤ 5. -/
def w2_3_4_5_m5_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (1, 1, 2, 2), (1, 2, 1, 2), (0, 1, 0, 3)]
theorem w2_3_4_5_m5 : resolvesB 2 3 4 5 w2_3_4_5_m5_Q = true := by decide

/-- 5 questions resolve the lock (3, 3, 3, 5): value ≤ 5. -/
def w3_3_3_5_m5_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (1, 1, 0, 1), (0, 2, 0, 2), (1, 2, 0, 3)]
theorem w3_3_3_5_m5 : resolvesB 3 3 3 5 w3_3_3_5_m5_Q = true := by decide

/-- 8 questions resolve the lock (2, 2, 2, 9): value ≤ 8. -/
def w2_2_2_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (1, 0, 0, 2), (1, 0, 0, 3), (0, 1, 1, 4), (0, 1, 1, 5), (1, 0, 0, 6), (0, 1, 1, 7)]
theorem w2_2_2_9_m8 : resolvesB 2 2 2 9 w2_2_2_9_m8_Q = true := by decide

/-- 6 questions resolve the lock (2, 3, 3, 7): value ≤ 6. -/
def w2_3_3_7_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (1, 0, 2, 2), (0, 1, 1, 3), (0, 1, 0, 4), (1, 1, 1, 5)]
theorem w2_3_3_7_m6 : resolvesB 2 3 3 7 w2_3_3_7_m6_Q = true := by decide

/-- 6 questions resolve the lock (2, 3, 4, 6): value ≤ 6. -/
def w2_3_4_6_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 0, 1), (0, 2, 1, 1), (1, 2, 2, 2), (1, 1, 1, 3), (0, 0, 2, 4)]
theorem w2_3_4_6_m6 : resolvesB 2 3 4 6 w2_3_4_6_m6_Q = true := by decide

/-- 6 questions resolve the lock (2, 3, 5, 5): value ≤ 6. -/
def w2_3_5_5_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 0), (0, 1, 2, 1), (1, 2, 3, 2), (1, 0, 4, 3), (1, 2, 2, 3)]
theorem w2_3_5_5_m6 : resolvesB 2 3 5 5 w2_3_5_5_m6_Q = true := by decide

/-- 6 questions resolve the lock (2, 4, 4, 5): value ≤ 6. -/
def w2_4_4_5_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (0, 1, 2, 1), (0, 2, 3, 1), (1, 0, 3, 2), (1, 0, 0, 3)]
theorem w2_4_4_5_m6 : resolvesB 2 4 4 5 w2_4_4_5_m6_Q = true := by decide

/-- 6 questions resolve the lock (3, 3, 3, 6): value ≤ 6. -/
def w3_3_3_6_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 0), (2, 0, 1, 1), (0, 2, 2, 2), (0, 0, 2, 3), (0, 2, 1, 4)]
theorem w3_3_3_6_m6 : resolvesB 3 3 3 6 w3_3_3_6_m6_Q = true := by decide

/-- 6 questions resolve the lock (3, 3, 4, 5): value ≤ 6. -/
def w3_3_4_5_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 0), (1, 1, 2, 1), (0, 0, 2, 2), (2, 0, 1, 3), (0, 2, 1, 3)]
theorem w3_3_4_5_m6 : resolvesB 3 3 4 5 w3_3_4_5_m6_Q = true := by decide

/-- 6 questions resolve the lock (3, 4, 4, 4): value ≤ 6. -/
def w3_4_4_4_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 0), (2, 1, 1, 1), (1, 0, 2, 1), (2, 2, 0, 1), (2, 2, 3, 2)]
theorem w3_4_4_4_m6 : resolvesB 3 4 4 4 w3_4_4_4_m6_Q = true := by decide

/-- 9 questions resolve the lock (2, 2, 2, 10): value ≤ 9. -/
def w2_2_2_10_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 0, 1), (1, 1, 1, 2), (1, 1, 1, 3), (1, 1, 1, 4), (1, 0, 1, 5), (1, 1, 1, 6), (0, 1, 1, 7), (0, 1, 1, 8)]
theorem w2_2_2_10_m9 : resolvesB 2 2 2 10 w2_2_2_10_m9_Q = true := by decide

/-- 8 questions resolve the lock (2, 2, 3, 9): value ≤ 8. -/
def w2_2_3_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (1, 0, 1, 2), (1, 1, 1, 3), (0, 0, 0, 4), (1, 0, 2, 5), (0, 0, 2, 6), (1, 1, 1, 7)]
theorem w2_2_3_9_m8 : resolvesB 2 2 3 9 w2_2_3_9_m8_Q = true := by decide

/-- 7 questions resolve the lock (2, 2, 6, 6): value ≤ 7. -/
def w2_2_6_6_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 0, 1), (0, 0, 0, 2), (0, 1, 1, 3), (1, 0, 2, 3), (0, 0, 3, 4), (0, 0, 4, 4)]
theorem w2_2_6_6_m7 : resolvesB 2 2 6 6 w2_2_6_6_m7_Q = true := by decide

/-- 7 questions resolve the lock (2, 3, 3, 8): value ≤ 7. -/
def w2_3_3_8_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (1, 1, 0, 2), (1, 2, 2, 3), (1, 1, 1, 4), (0, 2, 2, 5), (1, 2, 1, 6)]
theorem w2_3_3_8_m7 : resolvesB 2 3 3 8 w2_3_3_8_m7_Q = true := by decide

/-- 6 questions resolve the lock (2, 3, 4, 7): value ≤ 6. -/
def w2_3_4_7_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 1, 2), (0, 1, 2, 3), (0, 0, 2, 4), (1, 2, 1, 5)]
theorem w2_3_4_7_m6 : resolvesB 2 3 4 7 w2_3_4_7_m6_Q = true := by decide

/-- 6 questions resolve the lock (2, 3, 5, 6): value ≤ 6. -/
def w2_3_5_6_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (1, 1, 1, 2), (0, 2, 0, 3), (1, 2, 2, 4), (0, 2, 3, 4)]
theorem w2_3_5_6_m6 : resolvesB 2 3 5 6 w2_3_5_6_m6_Q = true := by decide

/-- 7 questions resolve the lock (2, 4, 4, 6): value ≤ 7. -/
def w2_4_4_6_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (0, 2, 1, 2), (0, 0, 2, 2), (0, 1, 0, 3), (0, 2, 2, 3), (0, 3, 2, 4)]
theorem w2_4_4_6_m7 : resolvesB 2 4 4 6 w2_4_4_6_m7_Q = true := by decide

/-- 7 questions resolve the lock (2, 4, 5, 5): value ≤ 7. -/
def w2_4_5_5_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (1, 2, 1, 2), (1, 0, 2, 2), (1, 3, 3, 2), (0, 2, 2, 2), (0, 1, 3, 3)]
theorem w2_4_5_5_m7 : resolvesB 2 4 5 5 w2_4_5_5_m7_Q = true := by decide

/-- 6 questions resolve the lock (3, 3, 3, 7): value ≤ 6. -/
def w3_3_3_7_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (0, 0, 1, 2), (0, 1, 0, 3), (0, 2, 1, 4), (1, 2, 2, 5)]
theorem w3_3_3_7_m6 : resolvesB 3 3 3 7 w3_3_3_7_m6_Q = true := by decide

/-- 6 questions resolve the lock (3, 3, 4, 6): value ≤ 6. -/
def w3_3_4_6_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (2, 1, 0, 1), (1, 2, 0, 2), (2, 2, 2, 3), (1, 0, 2, 4)]
theorem w3_3_4_6_m6 : resolvesB 3 3 4 6 w3_3_4_6_m6_Q = true := by decide

/-- 6 questions resolve the lock (3, 3, 5, 5): value ≤ 6. -/
def w3_3_5_5_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (1, 1, 1, 2), (0, 2, 0, 3), (0, 1, 2, 3), (1, 0, 3, 3)]
theorem w3_3_5_5_m6 : resolvesB 3 3 5 5 w3_3_5_5_m6_Q = true := by decide

/-- 6 questions resolve the lock (3, 4, 4, 5): value ≤ 6. -/
def w3_4_4_5_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (0, 2, 2, 2), (0, 0, 3, 3), (1, 3, 2, 3), (0, 2, 1, 3)]
theorem w3_4_4_5_m6 : resolvesB 3 4 4 5 w3_4_4_5_m6_Q = true := by decide

/-- 7 questions resolve the lock (4, 4, 4, 4): value ≤ 7. -/
def w4_4_4_4_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (2, 2, 1, 2), (3, 1, 2, 2), (1, 3, 2, 2), (2, 2, 2, 3), (2, 0, 3, 3)]
theorem w4_4_4_4_m7 : resolvesB 4 4 4 4 w4_4_4_4_m7_Q = true := by decide

/-- 10 questions resolve the lock (2, 2, 2, 11): value ≤ 10. -/
def w2_2_2_11_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 0, 1), (1, 1, 1, 2), (1, 1, 1, 3), (0, 1, 1, 4), (0, 1, 1, 5), (1, 1, 1, 6), (1, 1, 1, 7), (1, 0, 1, 8), (1, 1, 1, 9)]
theorem w2_2_2_11_m10 : resolvesB 2 2 2 11 w2_2_2_11_m10_Q = true := by decide

/-- 9 questions resolve the lock (2, 2, 3, 10): value ≤ 9. -/
def w2_2_3_10_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (0, 0, 1, 2), (1, 0, 1, 3), (0, 1, 0, 4), (1, 0, 1, 5), (0, 0, 0, 6), (1, 1, 0, 7), (1, 0, 1, 8)]
theorem w2_2_3_10_m9 : resolvesB 2 2 3 10 w2_2_3_10_m9_Q = true := by decide

/-- 8 questions resolve the lock (2, 2, 4, 9): value ≤ 8. -/
def w2_2_4_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (1, 0, 2, 2), (1, 0, 2, 3), (1, 0, 1, 4), (1, 0, 0, 5), (1, 0, 1, 6), (1, 0, 0, 7)]
theorem w2_2_4_9_m8 : resolvesB 2 2 4 9 w2_2_4_9_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 2, 5, 8): value ≤ 8. -/
def w2_2_5_8_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (0, 1, 1, 2), (0, 0, 1, 3), (1, 0, 2, 4), (1, 0, 3, 5), (0, 0, 4, 6), (0, 1, 2, 6)]
theorem w2_2_5_8_m8 : resolvesB 2 2 5 8 w2_2_5_8_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 2, 6, 7): value ≤ 8. -/
def w2_2_6_7_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (1, 1, 1, 2), (1, 0, 2, 3), (1, 0, 3, 3), (1, 0, 4, 4), (1, 0, 0, 5), (0, 0, 0, 6)]
theorem w2_2_6_7_m8 : resolvesB 2 2 6 7 w2_2_6_7_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 3, 3, 9): value ≤ 8. -/
def w2_3_3_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 0, 2), (0, 0, 1, 3), (1, 1, 1, 4), (0, 1, 0, 5), (0, 0, 2, 6), (1, 0, 0, 7)]
theorem w2_3_3_9_m8 : resolvesB 2 3 3 9 w2_3_3_9_m8_Q = true := by decide

/-- 7 questions resolve the lock (2, 3, 4, 8): value ≤ 7. -/
def w2_3_4_8_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (0, 1, 2, 2), (1, 0, 1, 3), (1, 0, 3, 4), (0, 2, 0, 5), (1, 2, 2, 6)]
theorem w2_3_4_8_m7 : resolvesB 2 3 4 8 w2_3_4_8_m7_Q = true := by decide

/-- 7 questions resolve the lock (2, 3, 5, 7): value ≤ 7. -/
def w2_3_5_7_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (0, 1, 2, 2), (0, 1, 0, 3), (0, 2, 2, 4), (0, 1, 3, 5), (0, 1, 1, 5)]
theorem w2_3_5_7_m7 : resolvesB 2 3 5 7 w2_3_5_7_m7_Q = true := by decide

/-- 7 questions resolve the lock (2, 3, 6, 6): value ≤ 7. -/
def w2_3_6_6_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 0, 1), (0, 2, 1, 2), (0, 1, 2, 3), (0, 1, 1, 4), (0, 2, 3, 5), (0, 2, 4, 5)]
theorem w2_3_6_6_m7 : resolvesB 2 3 6 6 w2_3_6_6_m7_Q = true := by decide

/-- 7 questions resolve the lock (2, 4, 4, 7): value ≤ 7. -/
def w2_4_4_7_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (0, 2, 2, 1), (0, 3, 3, 2), (0, 3, 0, 3), (0, 1, 2, 4), (0, 3, 2, 5)]
theorem w2_4_4_7_m7 : resolvesB 2 4 4 7 w2_4_4_7_m7_Q = true := by decide

/-- 7 questions resolve the lock (2, 4, 5, 6): value ≤ 7. -/
def w2_4_5_6_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 0, 1), (1, 0, 1, 2), (0, 1, 2, 3), (0, 0, 3, 3), (1, 2, 2, 3), (1, 3, 1, 4)]
theorem w2_4_5_6_m7 : resolvesB 2 4 5 6 w2_4_5_6_m7_Q = true := by decide

/-- 7 questions resolve the lock (2, 5, 5, 5): value ≤ 7. -/
def w2_5_5_5_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 0), (1, 2, 2, 0), (1, 0, 3, 1), (1, 3, 2, 1), (0, 0, 4, 2), (0, 2, 4, 3)]
theorem w2_5_5_5_m7 : resolvesB 2 5 5 5 w2_5_5_5_m7_Q = true := by decide

/-- 7 questions resolve the lock (3, 3, 3, 8): value ≤ 7. -/
def w3_3_3_8_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 1, 2), (2, 2, 1, 3), (0, 0, 2, 4), (1, 0, 2, 5), (1, 2, 2, 6)]
theorem w3_3_3_8_m7 : resolvesB 3 3 3 8 w3_3_3_8_m7_Q = true := by decide

/-- 6 questions resolve the lock (3, 3, 4, 7): value ≤ 6. -/
def w3_3_4_7_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 1), (0, 2, 2, 2), (1, 2, 0, 3), (2, 0, 1, 4), (1, 0, 2, 5)]
theorem w3_3_4_7_m6 : resolvesB 3 3 4 7 w3_3_4_7_m6_Q = true := by decide

/-- 6 questions resolve the lock (3, 3, 5, 6): value ≤ 6. -/
def w3_3_5_6_m6_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 1), (1, 0, 1, 2), (1, 1, 0, 3), (2, 0, 2, 4), (2, 1, 3, 4)]
theorem w3_3_5_6_m6 : resolvesB 3 3 5 6 w3_3_5_6_m6_Q = true := by decide

/-- 7 questions resolve the lock (3, 4, 4, 6): value ≤ 7. -/
def w3_4_4_6_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 0), (1, 2, 2, 0), (1, 3, 2, 1), (2, 2, 2, 2), (0, 1, 3, 3), (1, 0, 1, 4)]
theorem w3_4_4_6_m7 : resolvesB 3 4 4 6 w3_4_4_6_m7_Q = true := by decide

/-- 7 questions resolve the lock (3, 4, 5, 5): value ≤ 7. -/
def w3_4_5_5_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (2, 1, 2, 2), (2, 2, 1, 3), (2, 3, 3, 4), (2, 3, 0, 4), (0, 1, 4, 4)]
theorem w3_4_5_5_m7 : resolvesB 3 4 5 5 w3_4_5_5_m7_Q = true := by decide

/-- 7 questions resolve the lock (4, 4, 4, 5): value ≤ 7. -/
def w4_4_4_5_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (0, 0, 2, 0), (0, 2, 3, 1), (1, 1, 3, 2), (2, 3, 3, 3), (2, 2, 3, 4)]
theorem w4_4_4_5_m7 : resolvesB 4 4 4 5 w4_4_4_5_m7_Q = true := by decide

/-- 10 questions resolve the lock (2, 2, 3, 11): value ≤ 10. -/
def w2_2_3_11_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 1), (1, 0, 0, 2), (1, 1, 1, 3), (1, 0, 0, 4), (1, 1, 0, 5), (1, 0, 2, 6), (1, 0, 2, 7), (0, 0, 0, 8), (0, 1, 0, 9)]
theorem w2_2_3_11_m10 : resolvesB 2 2 3 11 w2_2_3_11_m10_Q = true := by decide

/-- 9 questions resolve the lock (2, 2, 4, 10): value ≤ 9. -/
def w2_2_4_10_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (1, 0, 2, 2), (0, 1, 1, 3), (1, 0, 3, 4), (0, 1, 0, 5), (1, 0, 0, 6), (1, 0, 2, 7), (1, 0, 1, 8)]
theorem w2_2_4_10_m9 : resolvesB 2 2 4 10 w2_2_4_10_m9_Q = true := by decide

/-- 8 questions resolve the lock (2, 2, 5, 9): value ≤ 8. -/
def w2_2_5_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (1, 0, 2, 2), (1, 0, 3, 3), (1, 0, 2, 4), (1, 0, 1, 5), (1, 0, 3, 6), (1, 0, 0, 7)]
theorem w2_2_5_9_m8 : resolvesB 2 2 5 9 w2_2_5_9_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 2, 6, 8): value ≤ 8. -/
def w2_2_6_8_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (0, 0, 2, 2), (0, 0, 2, 3), (1, 0, 1, 4), (0, 0, 0, 5), (1, 0, 3, 6), (0, 0, 4, 6)]
theorem w2_2_6_8_m8 : resolvesB 2 2 6 8 w2_2_6_8_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 2, 7, 7): value ≤ 8. -/
def w2_2_7_7_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (1, 1, 2, 1), (1, 0, 3, 1), (1, 0, 4, 2), (1, 0, 5, 3), (1, 0, 4, 4), (1, 1, 5, 5)]
theorem w2_2_7_7_m8 : resolvesB 2 2 7 7 w2_2_7_7_m8_Q = true := by decide

/-- 9 questions resolve the lock (2, 3, 3, 10): value ≤ 9. -/
def w2_3_3_10_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 1), (1, 0, 0, 2), (1, 0, 1, 3), (0, 0, 1, 4), (0, 2, 2, 5), (0, 1, 0, 6), (1, 2, 1, 7), (0, 0, 2, 8)]
theorem w2_3_3_10_m9 : resolvesB 2 3 3 10 w2_3_3_10_m9_Q = true := by decide

/-- 8 questions resolve the lock (2, 3, 4, 9): value ≤ 8. -/
def w2_3_4_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (0, 2, 2, 2), (1, 0, 1, 3), (1, 1, 3, 4), (1, 0, 2, 5), (1, 1, 3, 6), (1, 2, 1, 7)]
theorem w2_3_4_9_m8 : resolvesB 2 3 4 9 w2_3_4_9_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 3, 5, 8): value ≤ 8. -/
def w2_3_5_8_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 0, 1), (0, 1, 1, 2), (1, 1, 2, 3), (0, 1, 1, 3), (1, 0, 3, 4), (0, 1, 4, 5), (0, 1, 4, 6)]
theorem w2_3_5_8_m8 : resolvesB 2 3 5 8 w2_3_5_8_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 3, 6, 7): value ≤ 8. -/
def w2_3_6_7_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 0), (0, 1, 2, 0), (1, 1, 3, 1), (0, 2, 3, 2), (0, 1, 4, 3), (0, 1, 4, 4), (0, 2, 0, 5)]
theorem w2_3_6_7_m8 : resolvesB 2 3 6 7 w2_3_6_7_m8_Q = true := by decide

/-- 7 questions resolve the lock (2, 4, 4, 8): value ≤ 7. -/
def w2_4_4_8_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (0, 1, 2, 2), (0, 0, 3, 3), (0, 2, 2, 4), (1, 2, 3, 5), (0, 1, 0, 6)]
theorem w2_4_4_8_m7 : resolvesB 2 4 4 8 w2_4_4_8_m7_Q = true := by decide

/-- 7 questions resolve the lock (2, 4, 5, 7): value ≤ 7. -/
def w2_4_5_7_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (1, 2, 2, 1), (0, 0, 3, 2), (1, 3, 2, 3), (1, 3, 3, 4), (1, 2, 1, 5)]
theorem w2_4_5_7_m7 : resolvesB 2 4 5 7 w2_4_5_7_m7_Q = true := by decide

/-- 8 questions resolve the lock (2, 4, 6, 6): value ≤ 8. -/
def w2_4_6_6_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (0, 2, 2, 0), (0, 2, 3, 0), (0, 3, 1, 1), (0, 3, 0, 2), (1, 3, 4, 3), (0, 0, 4, 4)]
theorem w2_4_6_6_m8 : resolvesB 2 4 6 6 w2_4_6_6_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 5, 5, 6): value ≤ 8. -/
def w2_5_5_6_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 0), (1, 2, 2, 1), (0, 3, 3, 1), (1, 0, 2, 2), (1, 4, 2, 3), (1, 3, 0, 4), (0, 4, 1, 5)]
theorem w2_5_5_6_m8 : resolvesB 2 5 5 6 w2_5_5_6_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 3, 3, 9): value ≤ 8. -/
def w3_3_3_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 0, 1), (1, 1, 0, 2), (1, 1, 1, 3), (1, 0, 2, 4), (0, 2, 2, 5), (0, 2, 2, 6), (1, 2, 2, 7)]
theorem w3_3_3_9_m8 : resolvesB 3 3 3 9 w3_3_3_9_m8_Q = true := by decide

/-- 7 questions resolve the lock (3, 3, 4, 8): value ≤ 7. -/
def w3_3_4_8_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (2, 2, 0, 2), (0, 2, 2, 3), (1, 2, 2, 4), (1, 0, 3, 5), (1, 2, 1, 6)]
theorem w3_3_4_8_m7 : resolvesB 3 3 4 8 w3_3_4_8_m7_Q = true := by decide

/-- 7 questions resolve the lock (3, 3, 5, 7): value ≤ 7. -/
def w3_3_5_7_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (1, 1, 2, 2), (0, 2, 0, 3), (1, 0, 3, 4), (1, 1, 1, 5), (0, 1, 3, 6)]
theorem w3_3_5_7_m7 : resolvesB 3 3 5 7 w3_3_5_7_m7_Q = true := by decide

/-- 7 questions resolve the lock (3, 3, 6, 6): value ≤ 7. -/
def w3_3_6_6_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (2, 1, 0, 2), (2, 1, 2, 3), (2, 0, 1, 4), (0, 2, 3, 5), (0, 2, 4, 5)]
theorem w3_3_6_6_m7 : resolvesB 3 3 6 6 w3_3_6_6_m7_Q = true := by decide

/-- 7 questions resolve the lock (3, 4, 4, 7): value ≤ 7. -/
def w3_4_4_7_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (1, 2, 1, 1), (1, 3, 2, 2), (0, 2, 0, 3), (1, 1, 0, 4), (1, 0, 2, 5)]
theorem w3_4_4_7_m7 : resolvesB 3 4 4 7 w3_4_4_7_m7_Q = true := by decide

/-- 7 questions resolve the lock (3, 4, 5, 6): value ≤ 7. -/
def w3_4_5_6_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (1, 1, 2, 1), (1, 0, 3, 1), (0, 1, 3, 2), (2, 2, 0, 3), (1, 2, 4, 4)]
theorem w3_4_5_6_m7 : resolvesB 3 4 5 6 w3_4_5_6_m7_Q = true := by decide

/-- 7 questions resolve the lock (3, 5, 5, 5): value ≤ 7. -/
def w3_5_5_5_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 0, 1), (0, 1, 1, 2), (1, 2, 2, 2), (2, 3, 0, 2), (0, 3, 3, 3), (2, 4, 2, 3)]
theorem w3_5_5_5_m7 : resolvesB 3 5 5 5 w3_5_5_5_m7_Q = true := by decide

/-- 7 questions resolve the lock (4, 4, 4, 6): value ≤ 7. -/
def w4_4_4_6_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (1, 0, 2, 1), (1, 2, 0, 2), (0, 3, 2, 3), (2, 2, 1, 4), (2, 1, 2, 5)]
theorem w4_4_4_6_m7 : resolvesB 4 4 4 6 w4_4_4_6_m7_Q = true := by decide

/-- 7 questions resolve the lock (4, 4, 5, 5): value ≤ 7. -/
def w4_4_5_5_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (1, 2, 2, 0), (1, 3, 3, 0), (2, 3, 2, 1), (2, 1, 0, 2), (2, 0, 1, 3)]
theorem w4_4_5_5_m7 : resolvesB 4 4 5 5 w4_4_5_5_m7_Q = true := by decide

/-- 10 questions resolve the lock (2, 2, 4, 11): value ≤ 10. -/
def w2_2_4_11_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 0, 1), (1, 0, 0, 2), (1, 0, 0, 3), (1, 0, 1, 4), (1, 0, 0, 5), (1, 0, 0, 6), (1, 0, 2, 7), (1, 0, 2, 8), (1, 0, 1, 9)]
theorem w2_2_4_11_m10 : resolvesB 2 2 4 11 w2_2_4_11_m10_Q = true := by decide

/-- 9 questions resolve the lock (2, 2, 5, 10): value ≤ 9. -/
def w2_2_5_10_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (1, 0, 1, 2), (1, 0, 2, 3), (1, 0, 0, 4), (1, 0, 0, 5), (1, 0, 3, 6), (1, 0, 2, 7), (1, 0, 3, 8)]
theorem w2_2_5_10_m9 : resolvesB 2 2 5 10 w2_2_5_10_m9_Q = true := by decide

/-- 9 questions resolve the lock (2, 2, 6, 9): value ≤ 9. -/
def w2_2_6_9_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 0, 1), (0, 0, 1, 1), (0, 0, 2, 2), (1, 0, 2, 3), (0, 1, 3, 4), (0, 1, 4, 5), (0, 0, 3, 6), (0, 0, 4, 7)]
theorem w2_2_6_9_m9 : resolvesB 2 2 6 9 w2_2_6_9_m9_Q = true := by decide

/-- 9 questions resolve the lock (2, 2, 7, 8): value ≤ 9. -/
def w2_2_7_8_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (0, 0, 2, 2), (0, 0, 3, 3), (1, 0, 3, 4), (0, 0, 0, 5), (0, 0, 2, 6), (0, 0, 4, 7), (0, 1, 5, 7)]
theorem w2_2_7_8_m9 : resolvesB 2 2 7 8 w2_2_7_8_m9_Q = true := by decide

/-- 10 questions resolve the lock (2, 3, 3, 11): value ≤ 10. -/
def w2_3_3_11_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (0, 1, 2, 2), (1, 1, 1, 3), (0, 2, 2, 4), (0, 2, 2, 5), (0, 2, 2, 6), (0, 2, 2, 7), (0, 0, 2, 8), (0, 2, 2, 9)]
theorem w2_3_3_11_m10 : resolvesB 2 3 3 11 w2_3_3_11_m10_Q = true := by decide

/-- 9 questions resolve the lock (2, 3, 4, 10): value ≤ 9. -/
def w2_3_4_10_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 0, 1), (1, 1, 0, 2), (0, 2, 1, 3), (0, 1, 1, 4), (0, 1, 2, 5), (0, 1, 3, 6), (0, 0, 3, 7), (0, 0, 3, 8)]
theorem w2_3_4_10_m9 : resolvesB 2 3 4 10 w2_3_4_10_m9_Q = true := by decide

/-- 8 questions resolve the lock (2, 3, 5, 9): value ≤ 8. -/
def w2_3_5_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (0, 0, 1, 2), (0, 2, 2, 3), (0, 0, 3, 4), (1, 0, 0, 5), (1, 1, 3, 6), (1, 1, 2, 7)]
theorem w2_3_5_9_m8 : resolvesB 2 3 5 9 w2_3_5_9_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 3, 6, 8): value ≤ 8. -/
def w2_3_6_8_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (1, 1, 2, 1), (1, 0, 3, 2), (0, 0, 4, 3), (0, 1, 3, 4), (0, 0, 4, 5), (1, 2, 2, 6)]
theorem w2_3_6_8_m8 : resolvesB 2 3 6 8 w2_3_6_8_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 3, 7, 7): value ≤ 8. -/
def w2_3_7_7_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (0, 1, 2, 1), (0, 1, 3, 2), (1, 1, 4, 3), (0, 0, 5, 3), (1, 0, 3, 4), (0, 2, 0, 5)]
theorem w2_3_7_7_m8 : resolvesB 2 3 7 7 w2_3_7_7_m8_Q = true := by decide

/-- 8 questions resolve the lock (2, 4, 4, 9): value ≤ 8. -/
def w2_4_4_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (0, 2, 0, 2), (0, 1, 1, 3), (0, 2, 1, 4), (1, 2, 2, 5), (1, 0, 2, 6), (0, 0, 1, 7)]
theorem w2_4_4_9_m8 : resolvesB 2 4 4 9 w2_4_4_9_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 3, 4, 9): value ≤ 8. -/
def w3_3_4_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 0, 1), (0, 1, 1, 2), (1, 1, 2, 3), (2, 0, 3, 4), (1, 1, 2, 5), (0, 2, 3, 6), (1, 0, 3, 7)]
theorem w3_3_4_9_m8 : resolvesB 3 3 4 9 w3_3_4_9_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 3, 5, 8): value ≤ 8. -/
def w3_3_5_8_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 0, 1), (1, 1, 1, 1), (0, 1, 2, 2), (2, 1, 3, 3), (2, 0, 0, 4), (2, 2, 2, 5), (1, 1, 3, 6)]
theorem w3_3_5_8_m8 : resolvesB 3 3 5 8 w3_3_5_8_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 3, 6, 7): value ≤ 8. -/
def w3_3_6_7_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (1, 0, 0, 2), (1, 2, 1, 2), (2, 0, 2, 3), (0, 1, 3, 3), (0, 0, 4, 4), (2, 1, 4, 5)]
theorem w3_3_6_7_m8 : resolvesB 3 3 6 7 w3_3_6_7_m8_Q = true := by decide

/-- 7 questions resolve the lock (3, 4, 4, 8): value ≤ 7. -/
def w3_4_4_8_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (1, 1, 0, 2), (0, 2, 2, 3), (1, 2, 0, 4), (1, 3, 1, 5), (2, 1, 2, 6)]
theorem w3_4_4_8_m7 : resolvesB 3 4 4 8 w3_4_4_8_m7_Q = true := by decide

/-- 7 questions resolve the lock (3, 4, 5, 7): value ≤ 7. -/
def w3_4_5_7_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (2, 2, 1, 2), (2, 1, 2, 3), (1, 2, 2, 4), (1, 3, 1, 5), (2, 0, 3, 5)]
theorem w3_4_5_7_m7 : resolvesB 3 4 5 7 w3_4_5_7_m7_Q = true := by decide

/-- 8 questions resolve the lock (3, 4, 6, 6): value ≤ 8. -/
def w3_4_6_6_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 0), (0, 1, 2, 0), (2, 2, 3, 0), (2, 1, 4, 1), (1, 2, 5, 2), (1, 3, 4, 3), (2, 3, 3, 4)]
theorem w3_4_6_6_m8 : resolvesB 3 4 6 6 w3_4_6_6_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 5, 5, 6): value ≤ 8. -/
def w3_5_5_6_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 0, 1), (0, 1, 1, 2), (0, 2, 2, 3), (0, 1, 1, 4), (2, 2, 1, 4), (1, 0, 3, 4), (1, 3, 2, 5)]
theorem w3_5_5_6_m8 : resolvesB 3 5 5 6 w3_5_5_6_m8_Q = true := by decide

/-- 7 questions resolve the lock (4, 4, 4, 7): value ≤ 7. -/
def w4_4_4_7_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (2, 0, 2, 2), (0, 1, 3, 3), (0, 2, 1, 4), (1, 2, 3, 5), (2, 3, 0, 6)]
theorem w4_4_4_7_m7 : resolvesB 4 4 4 7 w4_4_4_7_m7_Q = true := by decide

/-- 10 questions resolve the lock (2, 2, 5, 11): value ≤ 10. -/
def w2_2_5_11_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 0, 1), (1, 0, 1, 2), (0, 0, 2, 3), (1, 0, 3, 4), (1, 0, 1, 5), (0, 1, 1, 6), (1, 0, 4, 7), (0, 0, 3, 8), (0, 0, 2, 9)]
theorem w2_2_5_11_m10 : resolvesB 2 2 5 11 w2_2_5_11_m10_Q = true := by decide

/-- 10 questions resolve the lock (2, 2, 6, 10): value ≤ 10. -/
def w2_2_6_10_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 0, 1), (0, 1, 1, 2), (1, 0, 1, 3), (1, 0, 2, 3), (1, 0, 3, 4), (0, 1, 3, 5), (0, 0, 4, 6), (1, 0, 5, 7), (0, 0, 4, 8)]
theorem w2_2_6_10_m10 : resolvesB 2 2 6 10 w2_2_6_10_m10_Q = true := by decide

/-- 10 questions resolve the lock (2, 2, 7, 9): value ≤ 10. -/
def w2_2_7_9_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 0), (1, 1, 2, 1), (1, 1, 3, 2), (1, 1, 4, 3), (1, 0, 1, 4), (1, 1, 2, 5), (1, 1, 4, 6), (1, 1, 5, 7), (1, 1, 5, 8)]
theorem w2_2_7_9_m10 : resolvesB 2 2 7 9 w2_2_7_9_m10_Q = true := by decide

/-- 10 questions resolve the lock (2, 2, 8, 8): value ≤ 10. -/
def w2_2_8_8_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (1, 1, 2, 1), (1, 1, 0, 2), (1, 0, 3, 3), (0, 1, 4, 3), (1, 1, 5, 4), (1, 1, 6, 4), (1, 1, 0, 5), (1, 1, 0, 6)]
theorem w2_2_8_8_m10 : resolvesB 2 2 8 8 w2_2_8_8_m10_Q = true := by decide

/-- 10 questions resolve the lock (2, 3, 4, 11): value ≤ 10. -/
def w2_3_4_11_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 0, 1), (0, 1, 1, 2), (0, 1, 2, 3), (0, 2, 3, 4), (0, 2, 3, 5), (0, 2, 3, 6), (0, 2, 0, 7), (0, 1, 3, 8), (0, 2, 2, 9)]
theorem w2_3_4_11_m10 : resolvesB 2 3 4 11 w2_3_4_11_m10_Q = true := by decide

/-- 9 questions resolve the lock (2, 3, 5, 10): value ≤ 9. -/
def w2_3_5_10_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (0, 1, 2, 2), (1, 1, 1, 3), (1, 1, 3, 4), (1, 0, 0, 5), (0, 0, 4, 6), (0, 1, 3, 7), (1, 2, 2, 8)]
theorem w2_3_5_10_m9 : resolvesB 2 3 5 10 w2_3_5_10_m9_Q = true := by decide

/-- 8 questions resolve the lock (3, 3, 5, 9): value ≤ 8. -/
def w3_3_5_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (1, 0, 2, 2), (2, 1, 3, 3), (0, 1, 2, 4), (1, 2, 3, 5), (1, 0, 1, 6), (2, 0, 0, 7)]
theorem w3_3_5_9_m8 : resolvesB 3 3 5 9 w3_3_5_9_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 3, 6, 8): value ≤ 8. -/
def w3_3_6_8_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 1), (1, 2, 0, 2), (1, 0, 1, 3), (1, 2, 2, 4), (1, 1, 3, 5), (2, 0, 4, 5), (0, 0, 2, 6)]
theorem w3_3_6_8_m8 : resolvesB 3 3 6 8 w3_3_6_8_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 3, 7, 7): value ≤ 8. -/
def w3_3_7_7_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 0), (1, 1, 2, 1), (0, 1, 3, 1), (2, 0, 4, 2), (1, 2, 4, 3), (1, 0, 5, 4), (2, 1, 5, 5)]
theorem w3_3_7_7_m8 : resolvesB 3 3 7 7 w3_3_7_7_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 4, 4, 9): value ≤ 8. -/
def w3_4_4_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (2, 1, 0, 2), (2, 2, 2, 3), (1, 0, 1, 4), (0, 2, 3, 5), (0, 3, 1, 6), (1, 2, 2, 7)]
theorem w3_4_4_9_m8 : resolvesB 3 4 4 9 w3_4_4_9_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 4, 5, 8): value ≤ 8. -/
def w3_4_5_8_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 1), (0, 0, 2, 2), (0, 1, 3, 3), (0, 2, 2, 4), (1, 2, 0, 5), (2, 2, 3, 6), (1, 0, 1, 6)]
theorem w3_4_5_8_m8 : resolvesB 3 4 5 8 w3_4_5_8_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 4, 6, 7): value ≤ 8. -/
def w3_4_6_7_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 0), (1, 1, 2, 0), (1, 2, 3, 1), (0, 3, 4, 2), (1, 0, 4, 3), (2, 3, 3, 4), (1, 3, 0, 5)]
theorem w3_4_6_7_m8 : resolvesB 3 4 6 7 w3_4_6_7_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 5, 5, 7): value ≤ 8. -/
def w3_5_5_7_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (2, 2, 2, 2), (1, 3, 3, 3), (2, 0, 1, 4), (2, 3, 0, 5), (1, 2, 3, 6), (0, 4, 3, 6)]
theorem w3_5_5_7_m8 : resolvesB 3 5 5 7 w3_5_5_7_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 5, 6, 6): value ≤ 8. -/
def w3_5_6_6_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 1), (1, 2, 0, 1), (0, 0, 0, 2), (2, 3, 0, 3), (2, 1, 2, 4), (2, 3, 3, 4), (2, 2, 4, 5)]
theorem w3_5_6_6_m8 : resolvesB 3 5 6 6 w3_5_6_6_m8_Q = true := by decide

/-- 7 questions resolve the lock (4, 4, 4, 8): value ≤ 7. -/
def w4_4_4_8_m7_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 1), (1, 2, 2, 2), (2, 3, 2, 3), (2, 2, 0, 4), (3, 0, 1, 5), (3, 1, 0, 6)]
theorem w4_4_4_8_m7 : resolvesB 4 4 4 8 w4_4_4_8_m7_Q = true := by decide

/-- 8 questions resolve the lock (4, 4, 5, 7): value ≤ 8. -/
def w4_4_5_7_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 0), (1, 2, 2, 1), (2, 1, 2, 2), (0, 3, 2, 3), (2, 2, 3, 4), (0, 1, 4, 4), (0, 0, 3, 5)]
theorem w4_4_5_7_m8 : resolvesB 4 4 5 7 w4_4_5_7_m8_Q = true := by decide

/-- 8 questions resolve the lock (4, 4, 6, 6): value ≤ 8. -/
def w4_4_6_6_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 0), (2, 0, 2, 0), (3, 2, 1, 1), (3, 2, 0, 2), (1, 2, 3, 3), (3, 1, 4, 3), (0, 1, 2, 4)]
theorem w4_4_6_6_m8 : resolvesB 4 4 6 6 w4_4_6_6_m8_Q = true := by decide

/-- 8 questions resolve the lock (4, 5, 5, 6): value ≤ 8. -/
def w4_5_5_6_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (0, 2, 0, 1), (1, 0, 1, 2), (0, 3, 1, 3), (2, 1, 2, 4), (3, 0, 3, 4), (2, 3, 3, 4)]
theorem w4_5_5_6_m8 : resolvesB 4 5 5 6 w4_5_5_6_m8_Q = true := by decide

/-- 8 questions resolve the lock (5, 5, 5, 5): value ≤ 8. -/
def w5_5_5_5_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (0, 2, 0, 2), (2, 3, 2, 3), (1, 2, 1, 3), (3, 2, 2, 4), (4, 0, 1, 4), (0, 2, 3, 4)]
theorem w5_5_5_5_m8 : resolvesB 5 5 5 5 w5_5_5_5_m8_Q = true := by decide

/-- 10 questions resolve the lock (2, 2, 6, 11): value ≤ 10. -/
def w2_2_6_11_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (0, 0, 0, 2), (0, 0, 2, 3), (0, 0, 3, 4), (0, 0, 4, 5), (1, 0, 1, 6), (0, 0, 3, 7), (0, 0, 2, 8), (1, 0, 4, 9)]
theorem w2_2_6_11_m10 : resolvesB 2 2 6 11 w2_2_6_11_m10_Q = true := by decide

/-- 10 questions resolve the lock (2, 2, 7, 10): value ≤ 10. -/
def w2_2_7_10_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (1, 1, 1, 2), (0, 1, 2, 3), (1, 1, 3, 4), (1, 1, 3, 5), (1, 1, 2, 6), (0, 1, 0, 7), (1, 1, 4, 8), (1, 1, 5, 8)]
theorem w2_2_7_10_m10 : resolvesB 2 2 7 10 w2_2_7_10_m10_Q = true := by decide

/-- 10 questions resolve the lock (2, 2, 8, 9): value ≤ 10. -/
def w2_2_8_9_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (1, 1, 1, 2), (1, 1, 2, 3), (1, 1, 3, 3), (1, 1, 0, 4), (1, 0, 4, 5), (1, 1, 5, 5), (0, 1, 6, 6), (1, 1, 6, 7)]
theorem w2_2_8_9_m10 : resolvesB 2 2 8 9 w2_2_8_9_m10_Q = true := by decide

/-- 9 questions resolve the lock (3, 3, 6, 9): value ≤ 9. -/
def w3_3_6_9_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (1, 1, 0, 1), (1, 2, 2, 2), (1, 2, 3, 3), (2, 0, 4, 4), (1, 2, 2, 5), (2, 2, 3, 6), (0, 0, 4, 7)]
theorem w3_3_6_9_m9 : resolvesB 3 3 6 9 w3_3_6_9_m9_Q = true := by decide

/-- 9 questions resolve the lock (3, 3, 7, 8): value ≤ 9. -/
def w3_3_7_8_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (1, 2, 0, 2), (2, 1, 2, 3), (2, 2, 3, 3), (1, 0, 1, 4), (2, 0, 4, 5), (1, 2, 5, 5), (0, 2, 4, 6)]
theorem w3_3_7_8_m9 : resolvesB 3 3 7 8 w3_3_7_8_m9_Q = true := by decide

/-- 8 questions resolve the lock (3, 4, 5, 9): value ≤ 8. -/
def w3_4_5_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (2, 1, 1, 2), (0, 1, 2, 3), (0, 0, 2, 4), (1, 2, 1, 5), (2, 2, 3, 6), (1, 3, 3, 7)]
theorem w3_4_5_9_m8 : resolvesB 3 4 5 9 w3_4_5_9_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 4, 6, 8): value ≤ 8. -/
def w3_4_6_8_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 0, 1), (0, 2, 1, 2), (1, 2, 2, 3), (1, 3, 3, 4), (0, 3, 4, 4), (1, 1, 1, 5), (0, 3, 2, 6)]
theorem w3_4_6_8_m8 : resolvesB 3 4 6 8 w3_4_6_8_m8_Q = true := by decide

/-- 8 questions resolve the lock (3, 4, 7, 7): value ≤ 8. -/
def w3_4_7_7_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 0), (0, 1, 2, 1), (1, 0, 3, 1), (0, 2, 4, 2), (2, 3, 4, 3), (2, 2, 5, 4), (1, 3, 5, 5)]
theorem w3_4_7_7_m8 : resolvesB 3 4 7 7 w3_4_7_7_m8_Q = true := by decide

/-- 9 questions resolve the lock (3, 5, 5, 8): value ≤ 9. -/
def w3_5_5_8_m9_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 0, 1, 1), (1, 1, 1, 2), (2, 2, 2, 3), (0, 3, 2, 4), (2, 3, 0, 5), (0, 2, 3, 6), (2, 2, 1, 7), (0, 4, 3, 7)]
theorem w3_5_5_8_m9 : resolvesB 3 5 5 8 w3_5_5_8_m9_Q = true := by decide

/-- 8 questions resolve the lock (4, 4, 4, 9): value ≤ 8. -/
def w4_4_4_9_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 1), (1, 1, 1, 2), (1, 0, 2, 3), (2, 0, 0, 4), (2, 0, 2, 5), (2, 2, 1, 6), (3, 2, 1, 7)]
theorem w4_4_4_9_m8 : resolvesB 4 4 4 9 w4_4_4_9_m8_Q = true := by decide

/-- 10 questions resolve the lock (3, 3, 7, 9): value ≤ 10. -/
def w3_3_7_9_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 1, 1), (1, 2, 1, 2), (1, 1, 0, 3), (0, 0, 2, 4), (0, 0, 3, 4), (0, 2, 4, 5), (0, 0, 5, 6), (0, 0, 6, 6), (2, 0, 5, 7)]
theorem w3_3_7_9_m10 : resolvesB 3 3 7 9 w3_3_7_9_m10_Q = true := by decide

/-- 10 questions resolve the lock (3, 3, 8, 8): value ≤ 10. -/
def w3_3_8_8_m10_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 0, 1, 1), (1, 0, 2, 1), (2, 1, 3, 2), (0, 2, 4, 2), (1, 0, 4, 3), (2, 0, 5, 4), (0, 2, 6, 4), (1, 2, 0, 5), (1, 2, 1, 6)]
theorem w3_3_8_8_m10 : resolvesB 3 3 8 8 w3_3_8_8_m10_Q = true := by decide

#print axioms w2_3_4_5_m5
#print axioms w3_3_3_5_m5
#print axioms w2_2_2_9_m8
#print axioms w2_3_3_7_m6
#print axioms w2_3_4_6_m6
#print axioms w2_3_5_5_m6
#print axioms w2_4_4_5_m6
#print axioms w3_3_3_6_m6
#print axioms w3_3_4_5_m6
#print axioms w3_4_4_4_m6
#print axioms w2_2_2_10_m9
#print axioms w2_2_3_9_m8
#print axioms w2_2_6_6_m7
#print axioms w2_3_3_8_m7
#print axioms w2_3_4_7_m6
#print axioms w2_3_5_6_m6
#print axioms w2_4_4_6_m7
#print axioms w2_4_5_5_m7
#print axioms w3_3_3_7_m6
#print axioms w3_3_4_6_m6
#print axioms w3_3_5_5_m6
#print axioms w3_4_4_5_m6
#print axioms w4_4_4_4_m7
#print axioms w2_2_2_11_m10
#print axioms w2_2_3_10_m9
#print axioms w2_2_4_9_m8
#print axioms w2_2_5_8_m8
#print axioms w2_2_6_7_m8
#print axioms w2_3_3_9_m8
#print axioms w2_3_4_8_m7
#print axioms w2_3_5_7_m7
#print axioms w2_3_6_6_m7
#print axioms w2_4_4_7_m7
#print axioms w2_4_5_6_m7
#print axioms w2_5_5_5_m7
#print axioms w3_3_3_8_m7
#print axioms w3_3_4_7_m6
#print axioms w3_3_5_6_m6
#print axioms w3_4_4_6_m7
#print axioms w3_4_5_5_m7
#print axioms w4_4_4_5_m7
#print axioms w2_2_3_11_m10
#print axioms w2_2_4_10_m9
#print axioms w2_2_5_9_m8
#print axioms w2_2_6_8_m8
#print axioms w2_2_7_7_m8
#print axioms w2_3_3_10_m9
#print axioms w2_3_4_9_m8
#print axioms w2_3_5_8_m8
#print axioms w2_3_6_7_m8
#print axioms w2_4_4_8_m7
#print axioms w2_4_5_7_m7
#print axioms w2_4_6_6_m8
#print axioms w2_5_5_6_m8
#print axioms w3_3_3_9_m8
#print axioms w3_3_4_8_m7
#print axioms w3_3_5_7_m7
#print axioms w3_3_6_6_m7
#print axioms w3_4_4_7_m7
#print axioms w3_4_5_6_m7
#print axioms w3_5_5_5_m7
#print axioms w4_4_4_6_m7
#print axioms w4_4_5_5_m7
#print axioms w2_2_4_11_m10
#print axioms w2_2_5_10_m9
#print axioms w2_2_6_9_m9
#print axioms w2_2_7_8_m9
#print axioms w2_3_3_11_m10
#print axioms w2_3_4_10_m9
#print axioms w2_3_5_9_m8
#print axioms w2_3_6_8_m8
#print axioms w2_3_7_7_m8
#print axioms w2_4_4_9_m8
#print axioms w3_3_4_9_m8
#print axioms w3_3_5_8_m8
#print axioms w3_3_6_7_m8
#print axioms w3_4_4_8_m7
#print axioms w3_4_5_7_m7
#print axioms w3_4_6_6_m8
#print axioms w3_5_5_6_m8
#print axioms w4_4_4_7_m7
#print axioms w2_2_5_11_m10
#print axioms w2_2_6_10_m10
#print axioms w2_2_7_9_m10
#print axioms w2_2_8_8_m10
#print axioms w2_3_4_11_m10
#print axioms w2_3_5_10_m9
#print axioms w3_3_5_9_m8
#print axioms w3_3_6_8_m8
#print axioms w3_3_7_7_m8
#print axioms w3_4_4_9_m8
#print axioms w3_4_5_8_m8
#print axioms w3_4_6_7_m8
#print axioms w3_5_5_7_m8
#print axioms w3_5_6_6_m8
#print axioms w4_4_4_8_m7
#print axioms w4_4_5_7_m8
#print axioms w4_4_6_6_m8
#print axioms w4_5_5_6_m8
#print axioms w5_5_5_5_m8
#print axioms w2_2_6_11_m10
#print axioms w2_2_7_10_m10
#print axioms w2_2_8_9_m10
#print axioms w3_3_6_9_m9
#print axioms w3_3_7_8_m9
#print axioms w3_4_5_9_m8
#print axioms w3_4_6_8_m8
#print axioms w3_4_7_7_m8
#print axioms w3_5_5_8_m9
#print axioms w4_4_4_9_m8
#print axioms w3_3_7_9_m10
#print axioms w3_3_8_8_m10

def w4_4_5_6_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (1, 1, 1, 1), (2, 2, 1, 1), (0, 1, 1, 2), (3, 1, 1, 2), (2, 0, 0, 3), (0, 3, 2, 4), (2, 0, 3, 4)]
theorem w4_4_5_6_m8 : resolvesB 4 4 5 6 w4_4_5_6_m8_Q = true := by decide
#print axioms w4_4_5_6_m8

def w4_5_5_5_m8_Q : List (Nat × Nat × Nat × Nat) := [(0, 0, 0, 0), (0, 1, 0, 0), (1, 2, 0, 0), (2, 3, 1, 0), (2, 2, 2, 0), (3, 2, 3, 1), (2, 4, 4, 2), (1, 3, 4, 3)]
theorem w4_5_5_5_m8 : resolvesB 4 5 5 5 w4_5_5_5_m8_Q = true := by decide
#print axioms w4_5_5_5_m8

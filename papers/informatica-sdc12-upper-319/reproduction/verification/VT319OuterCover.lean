def cap : Nat → Nat
  | 0 => 23 | 1 => 23 | 2 => 22 | 3 => 21 | 4 => 20 | 5 => 19 | 6 => 18 | 7 => 16 | 8 => 13 | _ => 0

def direct (a b c d : Nat) : Bool :=
  a ≤ 6 || b ≤ 6 || (a == 8 && b == 8)
  || (a == 7 && b == 8 && (c == 16 || d ≤ 12 || (c ≤ 15 && d == 13)))
  || (a == 7 && b == 7 && (c == 16 || d == 16 || min c d ≤ 14 || (c == 15 && d == 15)))

def coveredAll : Bool :=
  (List.range 9).all fun a => (List.range 9).all fun b =>
    (List.range (cap a + 1)).all fun c => (List.range (cap b + 1)).all fun d =>
      direct a b c d || direct b a d c

def countAll : Nat :=
  ((List.range 9).map fun a => ((List.range 9).map fun b => (cap a + 1) * (cap b + 1)).sum).sum

theorem outer_cover : coveredAll = true := by decide
theorem outer_count : countAll = 33856 := by decide

theorem outer_profile_covered (a b c d : Nat)
    (ha : a ≤ 8) (hb : b ≤ 8) (hc : c ≤ cap a) (hd : d ≤ cap b) :
    direct a b c d = true ∨ direct b a d c = true := by
  have h := outer_cover
  unfold coveredAll at h
  rw [List.all_eq_true] at h
  have h := h a (List.mem_range.mpr (Nat.lt_succ_of_le ha))
  rw [List.all_eq_true] at h
  have h := h b (List.mem_range.mpr (Nat.lt_succ_of_le hb))
  rw [List.all_eq_true] at h
  have h := h c (List.mem_range.mpr (Nat.lt_succ_of_le hc))
  rw [List.all_eq_true] at h
  have h := h d (List.mem_range.mpr (Nat.lt_succ_of_le hd))
  exact Bool.or_eq_true_iff.mp h

#print axioms outer_cover
#print axioms outer_count
#print axioms outer_profile_covered

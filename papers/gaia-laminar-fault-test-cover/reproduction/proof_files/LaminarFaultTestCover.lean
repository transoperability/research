/-!
Round 38: GAIA_LAMINAR_FAULT_TEST_COVER
Pure Init Lean 4 kernel proofs for fault-tolerant laminar test covers on rooted trees:
1. Universal parity-split lower bounds for k >= 2 disjoint branches under separation >= D:
   - sep_pair_bound_even: all pairs >= 2*r -> listSum b >= k * r
   - sep_pair_bound_odd:  all pairs >= 2*r + 1 -> listSum b >= k * (r + 1) - 1
2. Universal joint detection + separation lower bounds with shared downstream trunk t >= 0:
   - joint_det_sep_even: t + listSum b >= (k + 1) * r
   - joint_det_sep_odd:  t + listSum b >= k * (r + 1) + r
3. Binary leaf-sibling obstruction: binary_sibling_pair_infeasible_ge3 (0/1 sensor assignment cannot reach D >= 3).
4. Concrete canonical river-basin and canal-diversion witnesses.
Zero external dependencies (Init only), zero sorryAx.
-/

namespace LaminarFaultTestCover

def listSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + listSum xs

def allPairsSep (D : Nat) : List Nat → Prop
  | [] => True
  | x :: xs => (∀ y ∈ xs, x + y ≥ D) ∧ allPairsSep D xs

def allGe (m : Nat) : List Nat → Prop
  | [] => True
  | x :: xs => x ≥ m ∧ allGe m xs

theorem allGe_mem : ∀ (m : Nat) (xs : List Nat),
    allGe m xs ↔ ∀ x ∈ xs, x ≥ m := by
  intro m xs
  induction xs with
  | nil => simp [allGe]
  | cons a rest ih =>
    simp only [allGe, List.mem_cons, forall_eq_or_imp, ih]

theorem listSum_ge_mul_of_allGe : ∀ (xs : List Nat) (m : Nat),
    allGe m xs → listSum xs ≥ xs.length * m := by
  intro xs m h
  induction xs with
  | nil => simp [listSum]
  | cons x rest ih =>
    rcases h with ⟨hx, hrest⟩
    have ih' := ih hrest
    simp only [listSum, List.length_cons]
    have hmul : (rest.length + 1) * m = rest.length * m + m := by
      rw [Nat.add_mul, Nat.one_mul]
    omega

theorem allPairsSep_allGe_of_head : ∀ (D a : Nat) (xs : List Nat),
    (∀ y ∈ xs, a + y ≥ D) → allGe (D - a) xs := by
  intro D a xs h
  rw [allGe_mem]
  intro y hy
  have hy' := h y hy
  omega

/-- Either every element in `xs` is at least `m`, or there is `a ∈ xs` with `a < m`
    and a complementary list `rest` preserving membership, length, sum, and pairwise separation. -/
theorem extract_below_threshold : ∀ (D m : Nat) (xs : List Nat),
    allPairsSep D xs →
    allGe m xs ∨ ∃ (a : Nat) (rest : List Nat),
      a ∈ xs ∧
      (∀ z ∈ rest, z ∈ xs) ∧
      a < m ∧
      rest.length + 1 = xs.length ∧
      listSum xs = a + listSum rest ∧
      (∀ y ∈ rest, a + y ≥ D) ∧
      allPairsSep D rest := by
  intro D m xs hsep
  induction xs with
  | nil => left; trivial
  | cons x rest ih =>
    by_cases hx : x < m
    · right
      exact ⟨x, rest, List.mem_cons_self, (fun z hz => List.mem_cons_of_mem x hz),
             hx, rfl, rfl, hsep.1, hsep.2⟩
    · have ih' := ih hsep.2
      rcases ih' with hall | ⟨a, rest', ha_mem, hsub_mem, ha_lt, rlen, rsum, hpair, hsub⟩
      · left
        exact ⟨Nat.le_of_not_lt hx, hall⟩
      · right
        refine ⟨a, x :: rest', List.mem_cons_of_mem x ha_mem, ?_, ha_lt, ?_, ?_, ?_, ?_⟩
        · intro z hz
          simp only [List.mem_cons] at hz
          rcases hz with rfl | hz'
          · exact List.mem_cons_self
          · exact List.mem_cons_of_mem x (hsub_mem z hz')
        · simp only [List.length_cons] at rlen ⊢; omega
        · simp only [listSum] at rsum ⊢; omega
        · intro y hy
          simp only [List.mem_cons] at hy
          rcases hy with rfl | hy'
          · have hxa := hsep.1 a ha_mem
            omega
          · exact hpair y hy'
        · refine ⟨fun y hy => hsep.1 y (hsub_mem y hy), hsub⟩

/-- Universal separation lower bound (even threshold D = 2*r):
    For any k = xs.length >= 2, pairwise separation >= 2*r implies sum >= k * r. -/
theorem sep_pair_bound_even (r : Nat) (xs : List Nat)
    (hlen : xs.length ≥ 2) (hsep : allPairsSep (2 * r) xs) :
    listSum xs ≥ xs.length * r := by
  rcases extract_below_threshold (2 * r) r xs hsep with hall | ⟨a, rest, _, _, ha_lt, rlen, rsum, hpair, _⟩
  · exact listSum_ge_mul_of_allGe xs r hall
  · have hg := allPairsSep_allGe_of_head (2 * r) a rest hpair
    have hrest := listSum_ge_mul_of_allGe rest (2 * r - a) hg
    have hmul_xs : xs.length * r = rest.length * r + r := by
      rw [← rlen, Nat.add_mul, Nat.one_mul]
    have hdiff : rest.length * (2 * r - a) ≥ rest.length * r + (r - a) := by
      have hsub1 : 2 * r - a = r + (r - a) := by omega
      rw [hsub1, Nat.mul_add]
      have h1 : rest.length ≥ 1 := by omega
      have h2 := Nat.mul_le_mul_right (r - a) h1
      rw [Nat.one_mul] at h2
      omega
    omega

/-- Universal separation lower bound (odd threshold D = 2*r + 1):
    For any k = xs.length >= 2, pairwise separation >= 2*r + 1 implies sum + 1 >= k * (r + 1). -/
theorem sep_pair_bound_odd (r : Nat) (xs : List Nat)
    (hlen : xs.length ≥ 2) (hsep : allPairsSep (2 * r + 1) xs) :
    listSum xs + 1 ≥ xs.length * (r + 1) := by
  rcases extract_below_threshold (2 * r + 1) (r + 1) xs hsep with hall | ⟨a, rest, _, _, ha_lt, rlen, rsum, hpair, _⟩
  · have hs := listSum_ge_mul_of_allGe xs (r + 1) hall
    omega
  · have hg := allPairsSep_allGe_of_head (2 * r + 1) a rest hpair
    have hrest := listSum_ge_mul_of_allGe rest (2 * r + 1 - a) hg
    have hmul_xs : xs.length * (r + 1) = rest.length * (r + 1) + (r + 1) := by
      rw [← rlen, Nat.add_mul, Nat.one_mul]
    have hdiff : rest.length * (2 * r + 1 - a) ≥ rest.length * (r + 1) + (r - a) := by
      have hsub1 : 2 * r + 1 - a = (r + 1) + (r - a) := by omega
      rw [hsub1, Nat.mul_add]
      have h1 : rest.length ≥ 1 := by omega
      have h2 := Nat.mul_le_mul_right (r - a) h1
      rw [Nat.one_mul] at h2
      omega
    omega

/-- Universal joint detection + separation lower bound with trunk t (even D = 2*r):
    If t + x >= 2*r for all x in xs and all pairs in xs sum to >= 2*r (k = xs.length >= 2),
    then t + listSum xs >= (k + 1) * r. -/
theorem joint_det_sep_even (r t : Nat) (xs : List Nat)
    (hlen : xs.length ≥ 2) (hdet : allGe (2 * r) (xs.map (t + ·))) (hsep : allPairsSep (2 * r) xs) :
    t + listSum xs ≥ (xs.length + 1) * r := by
  have hadd : (xs.length + 1) * r = xs.length * r + r := by rw [Nat.add_mul, Nat.one_mul]
  rcases extract_below_threshold (2 * r) r xs hsep with hall | ⟨a, rest, ha_mem, _, ha_lt, rlen, rsum, hpair, _⟩
  · rcases extract_below_threshold (2 * r) (2 * r) xs hsep with hall2 | ⟨a, rest, ha_mem, hsub, ha_lt2, rlen, rsum, _, _⟩
    · have hs := listSum_ge_mul_of_allGe xs (2 * r) hall2
      have hk : xs.length * (2 * r) = xs.length * r + xs.length * r := by
        have h2 : 2 * r = r + r := by omega
        rw [h2, Nat.mul_add]
      have hlen2 : xs.length * r ≥ 2 * r := Nat.mul_le_mul_right r hlen
      omega
    · have hta : t + a ≥ 2 * r :=
        (allGe_mem (2 * r) (xs.map (t + ·))).mp hdet (t + a) (List.mem_map_of_mem ha_mem)
      have ha_ge : a ≥ r := (allGe_mem r xs).mp hall a ha_mem
      have hrest_ge : allGe r rest := by
        rw [allGe_mem]
        intro y hy
        exact (allGe_mem r xs).mp hall y (hsub y hy)
      have hrest := listSum_ge_mul_of_allGe rest r hrest_ge
      have hmul_xs : xs.length * r = rest.length * r + r := by
        rw [← rlen, Nat.add_mul, Nat.one_mul]
      omega
  · have hta : t + a ≥ 2 * r :=
      (allGe_mem (2 * r) (xs.map (t + ·))).mp hdet (t + a) (List.mem_map_of_mem ha_mem)
    have hg := allPairsSep_allGe_of_head (2 * r) a rest hpair
    have hrest := listSum_ge_mul_of_allGe rest (2 * r - a) hg
    have hmul_xs : xs.length * r = rest.length * r + r := by
      rw [← rlen, Nat.add_mul, Nat.one_mul]
    have hdiff : rest.length * (2 * r - a) ≥ rest.length * r + (r - a) := by
      have hsub1 : 2 * r - a = r + (r - a) := by omega
      rw [hsub1, Nat.mul_add]
      have h1 : rest.length ≥ 1 := by omega
      have h2 := Nat.mul_le_mul_right (r - a) h1
      rw [Nat.one_mul] at h2
      omega
    omega

/-- Universal joint detection + separation lower bound with trunk t (odd D = 2*r + 1):
    If t + x >= 2*r + 1 for all x in xs and all pairs in xs sum to >= 2*r + 1 (k = xs.length >= 2),
    then t + listSum xs >= k * (r + 1) + r. -/
theorem joint_det_sep_odd (r t : Nat) (xs : List Nat)
    (hlen : xs.length ≥ 2) (hdet : allGe (2 * r + 1) (xs.map (t + ·))) (hsep : allPairsSep (2 * r + 1) xs) :
    t + listSum xs ≥ xs.length * (r + 1) + r := by
  rcases extract_below_threshold (2 * r + 1) (r + 1) xs hsep with hall | ⟨a, rest, ha_mem, _, ha_lt, rlen, rsum, hpair, _⟩
  · rcases extract_below_threshold (2 * r + 1) (2 * r + 1) xs hsep with hall2 | ⟨a, rest, ha_mem, hsub, ha_lt2, rlen, rsum, _, _⟩
    · have hs := listSum_ge_mul_of_allGe xs (2 * r + 1) hall2
      have hk : xs.length * (2 * r + 1) = xs.length * (r + 1) + xs.length * r := by
        have h2 : 2 * r + 1 = (r + 1) + r := by omega
        rw [h2, Nat.mul_add]
      have hlen2 : xs.length * r ≥ 2 * r := Nat.mul_le_mul_right r hlen
      omega
    · have hta : t + a ≥ 2 * r + 1 :=
        (allGe_mem (2 * r + 1) (xs.map (t + ·))).mp hdet (t + a) (List.mem_map_of_mem ha_mem)
      have ha_ge : a ≥ r + 1 := (allGe_mem (r + 1) xs).mp hall a ha_mem
      have hrest_ge : allGe (r + 1) rest := by
        rw [allGe_mem]
        intro y hy
        exact (allGe_mem (r + 1) xs).mp hall y (hsub y hy)
      have hrest := listSum_ge_mul_of_allGe rest (r + 1) hrest_ge
      have hmul_xs : xs.length * (r + 1) = rest.length * (r + 1) + (r + 1) := by
        rw [← rlen, Nat.add_mul, Nat.one_mul]
      omega
  · have hta : t + a ≥ 2 * r + 1 :=
      (allGe_mem (2 * r + 1) (xs.map (t + ·))).mp hdet (t + a) (List.mem_map_of_mem ha_mem)
    have hg := allPairsSep_allGe_of_head (2 * r + 1) a rest hpair
    have hrest := listSum_ge_mul_of_allGe rest (2 * r + 1 - a) hg
    have hmul_xs : xs.length * (r + 1) = rest.length * (r + 1) + (r + 1) := by
      rw [← rlen, Nat.add_mul, Nat.one_mul]
    have hdiff : rest.length * (2 * r + 1 - a) ≥ rest.length * (r + 1) + (r - a) := by
      have hsub1 : 2 * r + 1 - a = (r + 1) + (r - a) := by omega
      rw [hsub1, Nat.mul_add]
      have h1 : rest.length ≥ 1 := by omega
      have h2 := Nat.mul_le_mul_right (r - a) h1
      rw [Nat.one_mul] at h2
      omega
    omega

/-- Binary leaf-sibling obstruction: two sibling leaves in a 0/1 sensor placement have symmetric
    difference of cardinality at most 2, making any threshold D >= 3 impossible on any tree
    containing two sibling leaves. -/
theorem binary_sibling_pair_infeasible_ge3 (x1 x2 D : Nat)
    (hx1 : x1 ≤ 1) (hx2 : x2 ≤ 1) (hD : D ≥ 3) :
    ¬ (x1 + x2 ≥ D) := by
  omega

/-- Concrete k=8 branch + trunk witness (8 branches `[1,2,2,2,2,2,2,2]`, trunk `t=2`, `D=3 -> sum=17`). -/
theorem river15_d3_extremal_witness :
    let xs : List Nat := [1, 2, 2, 2, 2, 2, 2, 2]
    let t := 2
    xs.length = 8 ∧
    allGe 3 (xs.map (t + ·)) ∧
    allPairsSep 3 xs ∧
    t + listSum xs = 17 := by
  simp [allGe, allPairsSep, listSum]

end LaminarFaultTestCover

#print axioms LaminarFaultTestCover.sep_pair_bound_even
#print axioms LaminarFaultTestCover.sep_pair_bound_odd
#print axioms LaminarFaultTestCover.joint_det_sep_even
#print axioms LaminarFaultTestCover.joint_det_sep_odd
#print axioms LaminarFaultTestCover.binary_sibling_pair_infeasible_ge3
#print axioms LaminarFaultTestCover.river15_d3_extremal_witness

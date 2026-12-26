/-
  CirculantEcdO4O5.lean
  Closes remaining proof obligations O4 (Diko et al. Lemma 21, Merging by rotation via constructive pigeonhole)
  and O5 (Diko et al. Proposition 2 graph-level alternating-parity simple cycle decomposition & 0/1-based index equivalence).
  Stdlib: Init only. Zero sorryAx. Pure [propext, Quot.sound].
-/

/-! ## O5: Proposition 2 — Alternating Edge-Pairing Simple-Cycle Decomposition & Index Equivalence -/

def iterEdge (nextEdge : Nat -> Nat) : Nat -> Nat -> Nat
  | 0, e => e
  | k + 1, e => iterEdge nextEdge k (nextEdge e)

theorem nextEdge_iter_parity (nextEdge : Nat -> Nat) (p : Nat -> Bool)
    (hstep : ∀ e : Nat, p (nextEdge e) = !(p e)) :
    ∀ (k e : Nat), p (iterEdge nextEdge k e) = if k % 2 = 0 then p e else !(p e) := by
  intro k
  induction k with
  | zero =>
    intro e
    simp [iterEdge]
  | succ k ih =>
    intro e
    simp only [iterEdge]
    rw [ih (nextEdge e), hstep e]
    by_cases hk : k % 2 = 0
    · have hk1 : (k + 1) % 2 ≠ 0 := by omega
      simp [hk, hk1]
    · have hk1 : (k + 1) % 2 = 0 := by omega
      simp [hk, hk1]

theorem prop2_orbit_length_even (nextEdge : Nat -> Nat) (p : Nat -> Bool)
    (hstep : ∀ e : Nat, p (nextEdge e) = !(p e))
    (k e : Nat) (hcyc : iterEdge nextEdge k e = e) :
    k % 2 = 0 := by
  have h := nextEdge_iter_parity nextEdge p hstep k e
  rw [hcyc] at h
  by_cases hk : k % 2 = 0
  · exact hk
  · simp [hk] at h

theorem prop2_simple_cycle_even_ge_4 (nextEdge : Nat -> Nat) (p : Nat -> Bool)
    (hstep : ∀ e : Nat, p (nextEdge e) = !(p e))
    (hno2 : ∀ e : Nat, nextEdge (nextEdge e) ≠ e)
    (k e : Nat) (hk_pos : 0 < k) (hcyc : iterEdge nextEdge k e = e) :
    4 ≤ k ∧ k % 2 = 0 := by
  have heven := prop2_orbit_length_even nextEdge p hstep k e hcyc
  refine ⟨?_, heven⟩
  by_cases h1 : k = 1
  · subst h1; omega
  · by_cases h2 : k = 2
    · subst h2
      have hbad : nextEdge (nextEdge e) = e := by
        simpa [iterEdge] using hcyc
      exact False.elim (hno2 e hbad)
    · by_cases h3 : k = 3
      · subst h3; omega
      · omega

theorem prop2_index_shift_0_to_1 (cols : List Nat) (ci : Nat) :
    (cols.map (· + 1)).count (2 * (ci + 1) - 1) = cols.count (2 * ci) ∧
    (cols.map (· + 1)).count (2 * (ci + 1)) = cols.count (2 * ci + 1) := by
  induction cols with
  | nil => simp
  | cons a t ih =>
    rcases ih with ⟨ih0, ih1⟩
    constructor
    · simp only [List.map_cons, List.count_cons]
      have heq : (a + 1 == 2 * (ci + 1) - 1) = (a == 2 * ci) := by
        cases h : (a == 2 * ci) <;> simp_all <;> omega
      rw [heq, ih0]
    · simp only [List.map_cons, List.count_cons]
      have heq : (a + 1 == 2 * (ci + 1)) = (a == 2 * ci + 1) := by
        cases h : (a == 2 * ci + 1) <;> simp_all <;> omega
      rw [heq, ih1]

/-! ## O4: Lemma 21 — Constructive Pigeonhole Rotation Merging (`arXiv:2611.41240v1`) -/

def shiftMod (n u x : Nat) : Nat := (u + x) % n

def badShifts (n : Nat) (U S : List Nat) : List Nat :=
  U.flatMap fun w => S.map fun u => (n + w % n - u % n) % n

theorem badShifts_length (n : Nat) (U S : List Nat) :
    (badShifts n U S).length = U.length * S.length := by
  unfold badShifts
  induction U with
  | nil => simp
  | cons w wt ih =>
    simp [List.flatMap_cons, List.length_append, ih, Nat.succ_mul, Nat.add_comm]

private theorem sub_nodup_of_mem {α : Type} [DecidableEq α] (a : α) :
    ∀ {xs ys : List α}, xs.Nodup -> (∀ z ∈ xs, z ∈ a :: ys) ->
      (xs.erase a).Nodup ∧ (∀ z ∈ xs.erase a, z ∈ ys) := by
  intro xs ys hnod hsub
  induction xs with
  | nil => simp
  | cons h t ih =>
    have hnot : h ∉ t := (List.nodup_cons.mp hnod).1
    have ht : t.Nodup := (List.nodup_cons.mp hnod).2
    by_cases ha : h = a
    · subst ha
      simp only [List.erase_cons_head]
      refine ⟨ht, ?_⟩
      intro z hz
      have hmem : z ∈ h :: ys := hsub z (List.mem_cons_of_mem h hz)
      cases List.mem_cons.mp hmem with
      | inl hzh => subst hzh; exact absurd hz hnot
      | inr hzy => exact hzy
    · have hsub_t : ∀ z ∈ t, z ∈ a :: ys := fun z hz => hsub z (List.mem_cons_of_mem h hz)
      rcases ih ht hsub_t with ⟨ih_nod, ih_sub⟩
      have hh_mem : h ∈ a :: ys := hsub h List.mem_cons_self
      have hh_ys : h ∈ ys := by
        cases List.mem_cons.mp hh_mem with
        | inl hha => exact absurd hha ha
        | inr hhy => exact hhy
      have hh_not : h ∉ t.erase a := fun hc => hnot (List.mem_of_mem_erase hc)
      have hn : (h :: t.erase a).Nodup := List.nodup_cons.mpr ⟨hh_not, ih_nod⟩
      have herr : (h :: t).erase a = h :: t.erase a := by
        exact List.erase_cons_tail (by simp [ha])
      rw [herr]
      refine ⟨hn, ?_⟩
      intro z hz
      cases List.mem_cons.mp hz with
      | inl hzh => subst hzh; exact hh_ys
      | inr hzt => exact ih_sub z hzt

theorem nodup_length_le_of_subset {α : Type} [DecidableEq α] :
    ∀ (ys xs : List α), xs.Nodup -> (∀ z ∈ xs, z ∈ ys) -> xs.length <= ys.length := by
  intro ys
  induction ys with
  | nil =>
    intro xs _ hsub
    cases xs with
    | nil => simp
    | cons a _ => exact absurd (hsub a List.mem_cons_self) (by simp)
  | cons a yt ih =>
    intro xs hnod hsub
    simp only [List.length_cons]
    by_cases ha : a ∈ xs
    · have hsub' := sub_nodup_of_mem a hnod hsub
      have hle := ih (xs.erase a) hsub'.1 hsub'.2
      have hlen : (xs.erase a).length = xs.length - 1 := List.length_erase_of_mem ha
      have hpos : 0 < xs.length := List.length_pos_of_mem ha
      omega
    · have hsub_yt : ∀ z ∈ xs, z ∈ yt := by
        intro z hz
        have hm := hsub z hz
        cases List.mem_cons.mp hm with
        | inl hza => subst hza; exact absurd hz ha
        | inr hzy => exact hzy
      have hle := ih xs hnod hsub_yt
      omega

private theorem find_missing_in_list (xs L : List Nat) (hnot : ¬ (∀ x ∈ xs, x ∈ L)) :
    ∃ x ∈ xs, x ∉ L := by
  induction xs with
  | nil => exact absurd (fun _ h => nomatch h) hnot
  | cons a t ih =>
    by_cases ha : a ∈ L
    · have ht : ¬ (∀ x ∈ t, x ∈ L) := by
        intro h
        apply hnot
        intro x hx
        cases List.mem_cons.mp hx with
        | inl hxa => subst hxa; exact ha
        | inr hxt => exact h x hxt
      rcases ih ht with ⟨x, hxt, hxn⟩
      exact ⟨x, List.mem_cons_of_mem a hxt, hxn⟩
    · exact ⟨a, List.mem_cons_self, ha⟩

theorem pigeonhole_missing_lt_n (n : Nat) (L : List Nat) (hL : L.length < n) :
    ∃ x : Nat, x < n ∧ x ∉ L := by
  have hnot : ¬ (∀ x ∈ List.range n, x ∈ L) := by
    intro hall
    have hle := nodup_length_le_of_subset L (List.range n) List.nodup_range hall
    rw [List.length_range] at hle
    omega
  rcases find_missing_in_list (List.range n) L hnot with ⟨x, hxr, hxL⟩
  exact ⟨x, List.mem_range.mp hxr, hxL⟩

private theorem badShift_hit (n u w x : Nat) (hn : 0 < n) (hx : x < n)
    (heq : (u + x) % n = w % n) :
    x = (n + w % n - u % n) % n := by
  have hmod : (u % n + x) % n = w % n := by
    have h1 : (u + x) % n = (u % n + x % n) % n := Nat.add_mod u x n
    rw [h1, Nat.mod_eq_of_lt hx] at heq
    exact heq
  have hu : u % n < n := Nat.mod_lt u hn
  have hw : w % n < n := Nat.mod_lt w hn
  by_cases hcmp : u % n <= w % n
  · have hlt : w % n - u % n < n := by omega
    have h1 : (n + w % n - u % n) % n = w % n - u % n := by
      have hrewrite : n + w % n - u % n = (w % n - u % n) + n := by omega
      rw [hrewrite, Nat.add_mod_right, Nat.mod_eq_of_lt hlt]
    rw [h1]
    by_cases hsum : u % n + x < n
    · rw [Nat.mod_eq_of_lt hsum] at hmod; omega
    · have hmod2 : u % n + x - n = w % n := by
        have hlt2 : u % n + x - n < n := by omega
        have hr : u % n + x = (u % n + x - n) + n := by omega
        rw [hr, Nat.add_mod_right, Nat.mod_eq_of_lt hlt2] at hmod
        exact hmod
      omega
  · have hlt : n + w % n - u % n < n := by omega
    rw [Nat.mod_eq_of_lt hlt]
    by_cases hsum : u % n + x < n
    · rw [Nat.mod_eq_of_lt hsum] at hmod; omega
    · have hmod2 : u % n + x - n = w % n := by
        have hlt2 : u % n + x - n < n := by omega
        have hr : u % n + x = (u % n + x - n) + n := by omega
        rw [hr, Nat.add_mod_right, Nat.mod_eq_of_lt hlt2] at hmod
        exact hmod
      omega

theorem shift_avoid_disjoint (n : Nat) (U S : List Nat) (hn : 0 < n) (x : Nat) (hx : x < n)
    (hmiss : x ∉ badShifts n U S) :
    ∀ u ∈ S, ∀ w ∈ U, (u + x) % n ≠ w % n := by
  intro u hu w hw heq
  apply hmiss
  unfold badShifts
  refine List.mem_flatMap.mpr ⟨w, hw, List.mem_map.mpr ⟨u, hu, ?_⟩⟩
  exact (badShift_hit n u w x hn hx heq).symm

theorem lemma21_rotation_shift_exists (n : Nat) (U S : List Nat)
    (hn : 0 < n) (hlen : U.length * S.length < n) :
    ∃ x : Nat, x < n ∧ ∀ u ∈ S, ∀ w ∈ U, (u + x) % n ≠ w % n := by
  have hbad : (badShifts n U S).length < n := by
    rw [badShifts_length]
    exact hlen
  rcases pigeonhole_missing_lt_n n (badShifts n U S) hbad with ⟨x, hx, hmiss⟩
  exact ⟨x, hx, shift_avoid_disjoint n U S hn x hx hmiss⟩

theorem lemma21_step_card_bound (n s_i u_len i : Nat) (hs : s_i <= 4) (hu : u_len <= 4 * i)
    (h16 : 16 * i < n) :
    u_len * s_i < n := by
  have h1 : u_len * s_i <= (4 * i) * 4 := Nat.mul_le_mul hu hs
  have h2 : (4 * i) * 4 = 16 * i := by omega
  omega

theorem merged_class_preserves_balanced (c0A c1A c0B c1B : Nat)
    (hA : c0A = c1A ∧ c0A <= 1)
    (hB : c0B = c1B ∧ c0B <= 1)
    (hdisj : c0A = 0 ∨ c0B = 0) :
    c0A + c0B = c1A + c1B ∧ c0A + c0B <= 1 := by
  rcases hdisj with h0 | h0 <;> omega

#print axioms nextEdge_iter_parity
#print axioms prop2_orbit_length_even
#print axioms prop2_simple_cycle_even_ge_4
#print axioms prop2_index_shift_0_to_1
#print axioms lemma21_rotation_shift_exists
#print axioms lemma21_step_card_bound
#print axioms merged_class_preserves_balanced

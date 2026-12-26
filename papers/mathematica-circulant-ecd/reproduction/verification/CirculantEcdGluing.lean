/-
  CirculantEcdGluing.lean
  Closes Proof Obligations O1 (arbitrary-k 1D splice induction for C_{B + k*L}(1, b))
  and O2 (arbitrary (a, b) 2D torus tile assembly for C_{3+2a} x C_{3+2b}),
  plus edgeValidBaseClean (no unused wrap parameter) and support-4 merging arithmetic.
  Stdlib: Init only. Zero sorryAx. Pure [propext, Quot.sound].
-/

def checkVertexCols (cols : List Nat) : Bool :=
  let okClass := fun (ci : Nat) =>
    let c0 := cols.count (2 * ci)
    let c1 := cols.count (2 * ci + 1)
    (c0 == c1) && (c0 <= 1)
  (cols.all (· < 6)) && okClass 0 && okClass 1 && okClass 2

def pieceVertexCols (len b v : Nat) (w s1 sb : List Nat) : List Nat :=
  let leftWires :=
    (if v == 0 then [w.getD 0 9] else []) ++
    (if v < b then [w.getD (v + 1) 9] else [])
  let rightWires :=
    (if v == len - 1 then [w.getD 0 9] else []) ++
    (if v + b >= len && v < len then [w.getD (v + b - len + 1) 9] else [])
  let int1 :=
    (if v > 0 then [s1.getD (v - 1) 9] else []) ++
    (if v + 1 < len then [s1.getD v 9] else [])
  let intb :=
    (if v >= b then [sb.getD (v - b) 9] else []) ++
    (if v + b < len then [sb.getD v 9] else [])
  leftWires ++ rightWires ++ int1 ++ intb

def edgeValidPiece (len b : Nat) (w s1 sb : List Nat) : Bool :=
  (w.length == b + 1) && (s1.length == len - 1) && (sb.length == len - b) &&
  ((List.range len).all fun v =>
    let all := pieceVertexCols len b v w s1 sb
    (all.length == 4) && checkVertexCols all)

def edgeValidBaseClean (B b : Nat) (w wrap s1 sb : List Nat) : Bool :=
  (wrap == w) && edgeValidPiece B b w s1 sb

def stripNoClass2 (w s1 sb : List Nat) : Bool :=
  (w.all (· < 4)) && (s1.all (· < 4)) && (sb.all (· < 4))

def allLt6 (xs : List Nat) : Prop := ∀ x ∈ xs, x < 6

theorem checkVertexCols_lt6 (xs : List Nat) (h : checkVertexCols xs = true) :
    allLt6 xs := by
  unfold checkVertexCols at h
  simp only [Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq] at h
  exact h.1.1.1

theorem checkVertexCols_of_counts (xs ys : List Nat)
    (hy : allLt6 ys)
    (hcnt : ∀ c : Nat, c < 6 → xs.count c = ys.count c)
    (hxs : checkVertexCols xs = true) :
    checkVertexCols ys = true := by
  unfold checkVertexCols at hxs ⊢
  simp only [Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq, beq_iff_eq] at hxs ⊢
  rcases hxs with ⟨⟨⟨_, h0⟩, h1⟩, h2⟩
  refine ⟨⟨⟨hy, ?_⟩, ?_⟩, ?_⟩
  · rw [← hcnt 0 (by omega), ← hcnt 1 (by omega)]; exact h0
  · rw [← hcnt 2 (by omega), ← hcnt 3 (by omega)]; exact h1
  · rw [← hcnt 4 (by omega), ← hcnt 5 (by omega)]; exact h2

theorem mem4_iff {a b c d x : Nat} :
    x ∈ [a, b, c, d] → x = a ∨ x = b ∨ x = c ∨ x = d := by
  intro hx
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hx
  exact hx

-- Explicit edge-colouring of C_{B + k * L}(1, b) for arbitrary k >= 0.
def splicedEdge1 (B L : Nat) (w b1 s1 : List Nat) (u : Nat) : Nat :=
  if u < B then
    if u == B - 1 then w.getD 0 9 else b1.getD u 9
  else
    let r := (u - B) % L
    if r == L - 1 then w.getD 0 9 else s1.getD r 9

def splicedEdgeB (B L b : Nat) (w bb sb : List Nat) (u : Nat) : Nat :=
  if u < B then
    if u + b >= B then w.getD (u + b - B + 1) 9 else bb.getD u 9
  else
    let r := (u - B) % L
    if r + b >= L then w.getD (r + b - L + 1) 9 else sb.getD r 9

def splicedIncidentCols (B L b k : Nat) (w b1 bb s1 sb : List Nat) (u : Nat) : List Nat :=
  let N := B + k * L
  [splicedEdge1 B L w b1 s1 ((u + N - 1) % N),
   splicedEdge1 B L w b1 s1 u,
   splicedEdgeB B L b w bb sb ((u + N - b) % N),
   splicedEdgeB B L b w bb sb u]

theorem piece_check_implies_four_balanced (len b v : Nat)
    (hb : 1 ≤ b) (hlen : 2 * b ≤ len) (hv : v < len)
    (w s1 sb : List Nat)
    (hPiece : checkVertexCols (pieceVertexCols len b v w s1 sb) = true) :
    checkVertexCols
      [(if v == 0 then w.getD 0 9 else s1.getD (v - 1) 9),
       (if v == len - 1 then w.getD 0 9 else s1.getD v 9),
       (if v < b then w.getD (v + 1) 9 else sb.getD (v - b) 9),
       (if v + b >= len then w.getD (v + b - len + 1) 9 else sb.getD v 9)] = true := by
  have hlt6 := checkVertexCols_lt6 _ hPiece
  unfold pieceVertexCols at hPiece hlt6
  by_cases hv0 : v = 0
  · subst hv0
    have h1 : (0 == 0) = true := rfl
    have h2 : 0 < b := hb
    have h3 : (0 == len - 1) = false := by simp; omega
    have h4 : (decide (0 + b >= len) && decide (0 < len)) = false := by
      simp only [Bool.and_eq_false_imp, decide_eq_true_eq, decide_eq_false_iff_not]; intro; omega
    have h4b : ¬ (0 + b >= len) := by omega
    have h5 : ¬ (0 > 0) := by omega
    have h6 : 0 + 1 < len := by omega
    have h7 : ¬ (0 >= b) := by omega
    have h8 : 0 + b < len := by omega
    simp only [h1, h2, h3, h4, h5, h6, h7, h8, Bool.false_eq_true, ↓reduceIte,
      List.nil_append, List.cons_append] at hPiece hlt6
    simp only [h1, h2, h3, h4b, Bool.false_eq_true, ↓reduceIte]
    apply checkVertexCols_of_counts [w.getD 0 9, w.getD 1 9, s1.getD 0 9, sb.getD 0 9]
      [w.getD 0 9, s1.getD 0 9, w.getD 1 9, sb.getD 0 9] _ _ hPiece
    · intro x hx
      rcases mem4_iff hx with rfl | rfl | rfl | rfl <;> apply hlt6 <;> simp
    · intro c _; simp [List.count_cons]; omega
  · have h1 : (v == 0) = false := by simp; exact hv0
    have h5 : v > 0 := by omega
    by_cases hvb : v < b
    · have h3 : (v == len - 1) = false := by simp; omega
      have h4 : (decide (v + b >= len) && decide (v < len)) = false := by
        simp only [Bool.and_eq_false_imp, decide_eq_true_eq, decide_eq_false_iff_not]; intro; omega
      have h4b : ¬ (v + b >= len) := by omega
      have h6 : v + 1 < len := by omega
      have h7 : ¬ (v >= b) := by omega
      have h8 : v + b < len := by omega
      simp only [h1, hvb, h3, h4, h5, h6, h7, h8, Bool.false_eq_true, ↓reduceIte,
        List.nil_append, List.cons_append] at hPiece hlt6
      simp only [h1, hvb, h3, h4b, Bool.false_eq_true, ↓reduceIte]
      apply checkVertexCols_of_counts [w.getD (v + 1) 9, s1.getD (v - 1) 9, s1.getD v 9, sb.getD v 9]
        [s1.getD (v - 1) 9, s1.getD v 9, w.getD (v + 1) 9, sb.getD v 9] _ _ hPiece
      · intro x hx
        rcases mem4_iff hx with rfl | rfl | rfl | rfl <;> apply hlt6 <;> simp
      · intro c _; simp [List.count_cons]; omega
    · have h7 : v >= b := by omega
      by_cases hvlast : v = len - 1
      · subst hvlast
        have h3 : (len - 1 == len - 1) = true := by simp
        have h4 : (decide (len - 1 + b >= len) && decide (len - 1 < len)) = true := by
          simp only [Bool.and_eq_true, decide_eq_true_eq]; omega
        have h4b : len - 1 + b >= len := by omega
        have h6 : ¬ (len - 1 + 1 < len) := by omega
        have h8 : ¬ (len - 1 + b < len) := by omega
        simp only [h1, hvb, h3, h4, h5, h6, h7, h8, Bool.false_eq_true, ↓reduceIte,
          List.append_nil, List.nil_append, List.cons_append] at hPiece hlt6
        simp only [h1, hvb, h3, h4b, ↓reduceIte]
        apply checkVertexCols_of_counts [w.getD 0 9, w.getD (len - 1 + b - len + 1) 9, s1.getD (len - 1 - 1) 9, sb.getD (len - 1 - b) 9]
          [s1.getD (len - 1 - 1) 9, w.getD 0 9, sb.getD (len - 1 - b) 9, w.getD (len - 1 + b - len + 1) 9] _ _ hPiece
        · intro x hx
          rcases mem4_iff hx with rfl | rfl | rfl | rfl <;> apply hlt6 <;> simp
        · intro c _; simp [List.count_cons]; omega
      · have h3 : (v == len - 1) = false := by simp; exact hvlast
        have h6 : v + 1 < len := by omega
        by_cases hvr : v + b >= len
        · have h4 : (decide (v + b >= len) && decide (v < len)) = true := by
            simp only [Bool.and_eq_true, decide_eq_true_eq]; exact ⟨hvr, hv⟩
          have h8 : ¬ (v + b < len) := by omega
          simp only [h1, hvb, h3, h4, h5, h6, h7, h8, Bool.false_eq_true, ↓reduceIte,
            List.append_nil, List.nil_append, List.cons_append] at hPiece hlt6
          simp only [h1, hvb, h3, hvr, ↓reduceIte]
          apply checkVertexCols_of_counts [w.getD (v + b - len + 1) 9, s1.getD (v - 1) 9, s1.getD v 9, sb.getD (v - b) 9]
            [s1.getD (v - 1) 9, s1.getD v 9, sb.getD (v - b) 9, w.getD (v + b - len + 1) 9] _ _ hPiece
          · intro x hx
            rcases mem4_iff hx with rfl | rfl | rfl | rfl <;> apply hlt6 <;> simp
          · intro c _; simp [List.count_cons]; omega
        · have h4 : (decide (v + b >= len) && decide (v < len)) = false := by
            simp only [Bool.and_eq_false_imp, decide_eq_true_eq, decide_eq_false_iff_not]; intro; omega
          have h8 : v + b < len := by omega
          simp only [h1, hvb, h3, h4, h5, h6, h7, h8, Bool.false_eq_true, ↓reduceIte,
            List.append_nil, List.nil_append, List.cons_append] at hPiece hlt6
          simp only [h1, hvb, h3, hvr, Bool.false_eq_true, ↓reduceIte]
          exact hPiece

theorem prev1_mod_eval (B L k u : Nat) (hB : 2 ≤ B) (hL : 2 ≤ L) (hu : u < B + k * L)
    (w b1 s1 : List Nat) :
    splicedEdge1 B L w b1 s1 ((u + (B + k * L) - 1) % (B + k * L)) =
      if u < B then
        if u == 0 then w.getD 0 9 else b1.getD (u - 1) 9
      else
        let r := (u - B) % L
        if r == 0 then w.getD 0 9 else s1.getD (r - 1) 9 := by
  let N := B + k * L
  change splicedEdge1 B L w b1 s1 ((u + N - 1) % N) = _
  by_cases hu0 : u = 0
  · subst hu0
    have hNdef : N = B + k * L := rfl
    have hmod : (0 + N - 1) % N = N - 1 := by
      have hlt : 0 + N - 1 < N := by rw [hNdef]; omega
      have h1 : (0 + N - 1) % N = 0 + N - 1 := Nat.mod_eq_of_lt hlt
      omega
    rw [hmod]
    have hB0 : 0 < B := by omega
    simp only [hB0, ↓reduceIte, beq_self_eq_true]
    cases k with
    | zero =>
      have hN : N = B := by simp [N]
      have hlt : B - 1 < B := by omega
      simp [splicedEdge1, hN, hlt]
    | succ k' =>
      have hLk : L ≤ (k' + 1) * L := Nat.le_mul_of_pos_left L (by omega)
      have hN : N = B + (k' + 1) * L := rfl
      have hge : ¬ (N - 1 < B) := by rw [hN]; omega
      have hsub : N - 1 - B = L * k' + (L - 1) := by
        rw [hN, Nat.add_mul, Nat.mul_comm k' L]; omega
      have hmodL : (N - 1 - B) % L = L - 1 := by
        rw [hsub, Nat.mul_add_mod_self_left, Nat.mod_eq_of_lt (by omega)]
      simp [splicedEdge1, hge, hmodL]
  · have hmod : (u + N - 1) % N = u - 1 := by
      have hN : N = B + k * L := rfl
      have h1 : u + N - 1 = (u - 1) + 1 * N := by rw [hN]; omega
      have hlt : u - 1 < N := by rw [hN]; omega
      rw [h1, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hlt]
    rw [hmod]
    by_cases huB : u < B
    · have h1 : u - 1 < B := by omega
      have h2 : (u - 1 == B - 1) = false := by simp; omega
      have h3 : (u == 0) = false := by simp; exact hu0
      simp [splicedEdge1, huB, h1, h2, h3]
    · have huBge : B ≤ u := Nat.le_of_not_lt huB
      by_cases huEqB : u = B
      · rw [huEqB]
        have h1 : B - 1 < B := by omega
        have hneqB : ¬ (B < B) := by omega
        have hr0 : (B - B) % L = 0 := by simp
        simp [splicedEdge1, hneqB, h1]
      · have huGtB : B < u := by omega
        have hge : ¬ (u - 1 < B) := by omega
        by_cases hr0 : (u - B) % L = 0
        · have hdvd : L ∣ (u - B) := Nat.dvd_of_mod_eq_zero hr0
          rcases hdvd with ⟨q, hq⟩
          have hq1 : 1 ≤ q := by
            rcases q with _ | q'
            · simp at hq; omega
            · omega
          have hsub : u - 1 - B = L * (q - 1) + (L - 1) := by
            have hql : L * q = L * (q - 1) + L := by
              cases q with
              | zero => omega
              | succ q' => rw [Nat.mul_succ]; simp
            omega
          have hmodL : (u - 1 - B) % L = L - 1 := by
            rw [hsub, Nat.mul_add_mod_self_left, Nat.mod_eq_of_lt (by omega)]
          simp [splicedEdge1, huB, hge, hr0, hmodL]
        · have hdiv := (Nat.div_add_mod (u - B) L).symm
          have hmodpos : 1 ≤ (u - B) % L := Nat.pos_of_ne_zero hr0
          have hsub1 : u - 1 - B = L * ((u - B) / L) + ((u - B) % L - 1) := by omega
          have hmodlt : (u - B) % L - 1 < L := by
            have := Nat.mod_lt (u - B) (by omega : 0 < L)
            omega
          have hmodL : (u - 1 - B) % L = (u - B) % L - 1 := by
            rw [hsub1, Nat.mul_add_mod_self_left, Nat.mod_eq_of_lt hmodlt]
          have hneqL : ((u - B) % L - 1 == L - 1) = false := by
            have := Nat.mod_lt (u - B) (by omega : 0 < L)
            simp; omega
          have hneq0 : ((u - B) % L == 0) = false := by simp; exact hr0
          simp [splicedEdge1, huB, hge, hmodL, hneqL, hneq0]

theorem prevb_mod_eval (B L b k u : Nat) (hb : 1 ≤ b) (hB : b + 1 ≤ B) (hL : b + 1 ≤ L)
    (hu : u < B + k * L) (w bb sb : List Nat) :
    splicedEdgeB B L b w bb sb ((u + (B + k * L) - b) % (B + k * L)) =
      if u < B then
        if u < b then w.getD (u + 1) 9 else bb.getD (u - b) 9
      else
        let r := (u - B) % L
        if r < b then w.getD (r + 1) 9 else sb.getD (r - b) 9 := by
  let N := B + k * L
  change splicedEdgeB B L b w bb sb ((u + N - b) % N) = _
  have hNdef : N = B + k * L := rfl
  by_cases hub : u < b
  · have huB : u < B := by omega
    have hmod : (u + N - b) % N = N - b + u := by
      have h1 : u + N - b = N - b + u := by rw [hNdef]; omega
      rw [h1, Nat.mod_eq_of_lt (by rw [hNdef]; omega)]
    rw [hmod]
    simp only [huB, hub, ↓reduceIte]
    cases k with
    | zero =>
      have hN : N = B := by simp [N]
      have h1 : B - b + u < B := by omega
      have h2 : B - b + u + b ≥ B := by omega
      have h3 : B - b + u + b - B + 1 = u + 1 := by omega
      simp [splicedEdgeB, hN, h1, h2, h3]
    | succ k' =>
      have hkL : L ≤ (k' + 1) * L := Nat.le_mul_of_pos_left L (by omega)
      have h1 : ¬ (N - b + u < B) := by rw [hNdef]; omega
      have hsub : N - b + u - B = L * k' + (L - b + u) := by
        rw [hNdef, Nat.add_mul, Nat.mul_comm k' L]; omega
      have hlt : L - b + u < L := by omega
      have hmodL : (N - b + u - B) % L = L - b + u := by
        rw [hsub, Nat.mul_add_mod_self_left, Nat.mod_eq_of_lt hlt]
      have h2 : L - b + u + b ≥ L := by omega
      have h3 : L - b + u + b - L + 1 = u + 1 := by omega
      simp [splicedEdgeB, h1, hmodL, h2, h3]
  · have hubge : b ≤ u := Nat.le_of_not_lt hub
    have hmod : (u + N - b) % N = u - b := by
      have h1 : u + N - b = (u - b) + 1 * N := by rw [hNdef]; omega
      have hlt : u - b < N := by rw [hNdef]; omega
      rw [h1, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hlt]
    rw [hmod]
    by_cases huB : u < B
    · have h1 : u - b < B := by omega
      have h2 : ¬ (u - b + b ≥ B) := by omega
      simp [splicedEdgeB, huB, hub, h1, h2]
    · have huBge : B ≤ u := Nat.le_of_not_lt huB
      by_cases hsubL : u - B < L
      · have hmodEq : (u - B) % L = u - B := Nat.mod_eq_of_lt hsubL
        by_cases hrb : (u - B) % L < b
        · have h1 : u - b < B := by omega
          have h2 : u - b + b ≥ B := by omega
          have h3 : u - b + b - B + 1 = (u - B) % L + 1 := by omega
          simp [splicedEdgeB, huB, hrb, h1, h2, h3]
        · have h1 : ¬ (u - b < B) := by omega
          have hsub : u - b - B = (u - B) % L - b := by omega
          have hlt2 : (u - B) % L - b < L := by omega
          have h2 : ¬ ((u - B) % L - b + b ≥ L) := by omega
          simp [splicedEdgeB, huB, hrb, h1, hsub, Nat.mod_eq_of_lt hlt2, h2]
      · have hgeL : L ≤ u - B := Nat.le_of_not_lt hsubL
        have h1 : ¬ (u - b < B) := by omega
        have hsubswap : u - b - B = u - B - b := by omega
        by_cases hrb : (u - B) % L < b
        · have hdiv := (Nat.div_add_mod (u - B) L).symm
          have hmlt := Nat.mod_lt (u - B) (by omega : 0 < L)
          have hq : 1 ≤ (u - B) / L := Nat.div_pos hgeL (by omega)
          have hqsub : L * ((u - B) / L) = L * ((u - B) / L - 1) + L := by
            cases hq' : (u - B) / L with
            | zero => omega
            | succ q'' => rw [Nat.mul_succ]; simp
          have hsub : u - b - B = L * ((u - B) / L - 1) + (L - b + (u - B) % L) := by
            omega
          have hlt2 : L - b + (u - B) % L < L := by omega
          have hmodL : (u - b - B) % L = L - b + (u - B) % L := by
            rw [hsub, Nat.mul_add_mod_self_left, Nat.mod_eq_of_lt hlt2]
          have h2 : L - b + (u - B) % L + b ≥ L := by omega
          have h3 : L - b + (u - B) % L + b - L + 1 = (u - B) % L + 1 := by omega
          simp [splicedEdgeB, huB, h1, hrb, hmodL, h2, h3]
        · have hdiv := (Nat.div_add_mod (u - B) L).symm
          have hmlt := Nat.mod_lt (u - B) (by omega : 0 < L)
          have hsub : u - b - B = L * ((u - B) / L) + ((u - B) % L - b) := by
            omega
          have hlt2 : (u - B) % L - b < L := by omega
          have hmodL : (u - b - B) % L = (u - B) % L - b := by
            rw [hsub, Nat.mul_add_mod_self_left, Nat.mod_eq_of_lt hlt2]
          have h2 : ¬ ((u - B) % L - b + b ≥ L) := by omega
          simp [splicedEdgeB, huB, h1, hrb, hmodL, h2]

-- Main O1 Theorem: arbitrary-k 1D splicing preserves vertex balance everywhere in C_{B + k * L}(1, b)!
theorem splice_induction_balanced
    (B L b k : Nat) (hb : 1 ≤ b) (hB : 2 * b ≤ B) (hL : 2 * b ≤ L)
    (w b1 bb s1 sb : List Nat)
    (hBase : edgeValidPiece B b w b1 bb = true)
    (hStrip : edgeValidPiece L b w s1 sb = true)
    (u : Nat) (hu : u < B + k * L) :
    checkVertexCols (splicedIncidentCols B L b k w b1 bb s1 sb u) = true := by
  have hB2 : 2 ≤ B := by omega
  have hL2 : 2 ≤ L := by omega
  have hB1 : b + 1 ≤ B := by omega
  have hL1 : b + 1 ≤ L := by omega
  unfold edgeValidPiece at hBase hStrip
  simp only [Bool.and_eq_true, List.all_eq_true, List.mem_range] at hBase hStrip
  rcases hBase with ⟨_, hBaseV⟩
  rcases hStrip with ⟨_, hStripV⟩
  dsimp only [splicedIncidentCols]
  rw [prev1_mod_eval B L k u hB2 hL2 hu w b1 s1, prevb_mod_eval B L b k u hb hB1 hL1 hu w bb sb]
  by_cases huB : u < B
  · simp only [splicedEdge1, splicedEdgeB, huB, ↓reduceIte]
    exact piece_check_implies_four_balanced B b u hb hB huB w b1 bb (hBaseV u huB).2
  · have hr : (u - B) % L < L := Nat.mod_lt (u - B) (by omega)
    simp only [splicedEdge1, splicedEdgeB, huB, ↓reduceIte]
    exact piece_check_implies_four_balanced L b ((u - B) % L) hb hL hr w s1 sb (hStripV ((u - B) % L) hr).2

-- O1 Class-2 Preservation: all boundary & strip edges have colour < 4,
-- so class 2 on C_{B + k * L}(1, b) stays identically confined to the base's internal edges!
theorem splice_induction_no_extra_class2
    (B L b : Nat) (hB : b + 1 ≤ B) (hL : b + 1 ≤ L) (hb : 1 ≤ b)
    (w b1 bb s1 sb : List Nat)
    (hwLen : w.length = b + 1) (hs1Len : s1.length = L - 1) (hsbLen : sb.length = L - b)
    (hNo : stripNoClass2 w s1 sb = true) (u : Nat) :
    (u ≥ B → splicedEdge1 B L w b1 s1 u < 4 ∧ splicedEdgeB B L b w bb sb u < 4) ∧
    (u == B - 1 → splicedEdge1 B L w b1 s1 u < 4) ∧
    (u < B → u + b ≥ B → splicedEdgeB B L b w bb sb u < 4) := by
  unfold stripNoClass2 at hNo
  simp only [Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq] at hNo
  rcases hNo with ⟨⟨hw, hs1⟩, hsb⟩
  have hget : ∀ (l : List Nat), (∀ x ∈ l, x < 4) → ∀ i : Nat, i < l.length → l.getD i 9 < 4 := by
    intro l hl i hi
    have hmem : l[i] ∈ l := List.getElem_mem hi
    have hgd : l.getD i 9 = l[i] := by simp [List.getD, List.getElem?_eq_getElem hi]
    rw [hgd]
    exact hl l[i] hmem
  have hw0 : w.getD 0 9 < 4 := hget w hw 0 (by omega)
  refine ⟨?_, ?_, ?_⟩
  · intro huB
    have hnot : ¬ (u < B) := by omega
    have hrlt : (u - B) % L < L := Nat.mod_lt (u - B) (by omega)
    constructor
    · simp only [splicedEdge1, hnot, ↓reduceIte]
      split
      · exact hw0
      · rename_i hneq
        have hlt1 : (u - B) % L < s1.length := by
          simp [beq_iff_eq] at hneq; omega
        exact hget s1 hs1 ((u - B) % L) hlt1
    · simp only [splicedEdgeB, hnot, ↓reduceIte]
      split
      · rename_i hge
        have hltw : (u - B) % L + b - L + 1 < w.length := by omega
        exact hget w hw _ hltw
      · rename_i hlt
        have hltb : (u - B) % L < sb.length := by omega
        exact hget sb hsb ((u - B) % L) hltb
  · intro heq
    simp only [beq_iff_eq] at heq
    subst heq
    have huB : B - 1 < B := by omega
    simp only [splicedEdge1, huB, beq_self_eq_true, ↓reduceIte]
    exact hw0
  · intro huB hge
    simp only [splicedEdgeB, huB, hge, ↓reduceIte]
    have hltw : u + b - B + 1 < w.length := by omega
    exact hget w hw _ hltw

-- O2: General 2D Torus Block Assembly for C_{3+2a} x C_{3+2b}
def patch_3x3_cols : List Nat := [3, 5, 2, 1, 5, 3, 3, 1, 0, 2, 4, 0, 3, 4, 2, 1, 0, 2]
def patch_3x2_cols : List Nat := [3, 3, 0, 1, 1, 3, 3, 3, 2, 1, 2, 0, 1, 2, 0]
def patch_2x3_cols : List Nat := [3, 1, 2, 3, 1, 2, 2, 2, 0, 3, 3, 0, 1, 1, 0]
def patch_2x2_cols : List Nat := [3, 3, 2, 3, 3, 2, 1, 1, 0, 1, 1, 0]

def patchCols (rb0 cb0 : Bool) : List Nat :=
  match rb0, cb0 with
  | true, true   => patch_3x3_cols
  | true, false  => patch_3x2_cols
  | false, true  => patch_2x3_cols
  | false, false => patch_2x2_cols

def tileRightH (rb0 cb0 : Bool) (lr lc : Nat) : Nat :=
  let C := if cb0 then 3 else 2
  let hPerRow := if cb0 then C else C + 1
  let cols := patchCols rb0 cb0
  let hBase := lr * hPerRow
  if cb0 then
    if lc == C - 1 then cols.getD hBase 9 else cols.getD (hBase + lc + 1) 9
  else
    if lc == C - 1 then cols.getD (hBase + 1) 9 else cols.getD (hBase + 2 + lc) 9

def tileLeftH (rb0 cb0 : Bool) (lr lc : Nat) : Nat :=
  let C := if cb0 then 3 else 2
  let hPerRow := if cb0 then C else C + 1
  let cols := patchCols rb0 cb0
  let hBase := lr * hPerRow
  if cb0 then
    if lc == 0 then cols.getD hBase 9 else cols.getD (hBase + lc) 9
  else
    if lc == 0 then cols.getD hBase 9 else cols.getD (hBase + 1 + lc) 9

def tileBotV (rb0 cb0 : Bool) (lr lc : Nat) : Nat :=
  let R := if rb0 then 3 else 2
  let C := if cb0 then 3 else 2
  let totalH := R * (if cb0 then C else C + 1)
  let vPerCol := if rb0 then R else R + 1
  let cols := patchCols rb0 cb0
  let vBase := totalH + lc * vPerCol
  if rb0 then
    if lr == R - 1 then cols.getD vBase 9 else cols.getD (vBase + lr + 1) 9
  else
    if lr == R - 1 then cols.getD (vBase + 1) 9 else cols.getD (vBase + 2 + lr) 9

def tileTopV (rb0 cb0 : Bool) (lr lc : Nat) : Nat :=
  let R := if rb0 then 3 else 2
  let C := if cb0 then 3 else 2
  let totalH := R * (if cb0 then C else C + 1)
  let vPerCol := if rb0 then R else R + 1
  let cols := patchCols rb0 cb0
  let vBase := totalH + lc * vPerCol
  if rb0 then
    if lr == 0 then cols.getD vBase 9 else cols.getD (vBase + lr) 9
  else
    if lr == 0 then cols.getD vBase 9 else cols.getD (vBase + 1 + lr) 9

def torusRowBlock (r : Nat) : Bool × Nat :=
  if r < 3 then (true, r) else (false, (r - 3) % 2)

def torusColBlock (c : Nat) : Bool × Nat :=
  if c < 3 then (true, c) else (false, (c - 3) % 2)

def torusEdgeH (r c : Nat) : Nat :=
  let (rb0, lr) := torusRowBlock r
  let (cb0, lc) := torusColBlock c
  tileRightH rb0 cb0 lr lc

def torusEdgeV (r c : Nat) : Nat :=
  let (rb0, lr) := torusRowBlock r
  let (cb0, lc) := torusColBlock c
  tileBotV rb0 cb0 lr lc

theorem torus_all_25_states_valid :
    ([true, false].all fun rb0 =>
      [true, false].all fun cb0 =>
        let R := if rb0 then 3 else 2
        let C := if cb0 then 3 else 2
        (List.range R).all fun lr =>
          (List.range C).all fun lc =>
            checkVertexCols [tileLeftH rb0 cb0 lr lc, tileRightH rb0 cb0 lr lc,
                             tileTopV rb0 cb0 lr lc, tileBotV rb0 cb0 lr lc]) = true := by
  decide

theorem torus_wire_handoff_H :
    ([true, false].all fun rb0 =>
      let R := if rb0 then 3 else 2
      (List.range R).all fun lr =>
        (tileRightH rb0 true lr 2 == tileLeftH rb0 false lr 0) &&
        (tileRightH rb0 false lr 1 == tileLeftH rb0 true lr 0) &&
        (tileRightH rb0 false lr 1 == tileLeftH rb0 false lr 0) &&
        (tileRightH rb0 true lr 2 == tileLeftH rb0 true lr 0)) = true := by
  decide

theorem torus_wire_handoff_V :
    ([true, false].all fun cb0 =>
      let C := if cb0 then 3 else 2
      (List.range C).all fun lc =>
        (tileBotV true cb0 2 lc == tileTopV false cb0 0 lc) &&
        (tileBotV false cb0 1 lc == tileTopV true cb0 0 lc) &&
        (tileBotV false cb0 1 lc == tileTopV false cb0 0 lc) &&
        (tileBotV true cb0 2 lc == tileTopV true cb0 0 lc)) = true := by
  decide

theorem torus_cls2_confined_corner :
    ([true, false].all fun rb0 =>
      [true, false].all fun cb0 =>
        let R := if rb0 then 3 else 2
        let C := if cb0 then 3 else 2
        (List.range R).all fun lr =>
          (List.range C).all fun lc =>
            let hOk := if (rb0 && cb0 && lc < 2) then true else tileRightH rb0 cb0 lr lc < 4
            let vOk := if (rb0 && cb0 && lr < 2) then true else tileBotV rb0 cb0 lr lc < 4
            hOk && vOk) = true := by
  decide

theorem tileLeftH_seam (rb0 cb0 : Bool) (lr : Nat) (hlr : lr < if rb0 then 3 else 2) :
    (tileRightH rb0 true lr 2 = tileLeftH rb0 cb0 lr 0) ∧
    (tileRightH rb0 false lr 1 = tileLeftH rb0 cb0 lr 0) := by
  have hh := torus_wire_handoff_H
  simp only [List.all_eq_true, List.mem_cons, List.not_mem_nil, or_false,
    List.mem_range, Bool.and_eq_true, beq_iff_eq] at hh
  have h1 := hh rb0 (by cases rb0 <;> simp) lr hlr
  cases cb0 <;> constructor <;> omega

theorem tileTopV_seam (rb0 cb0 : Bool) (lc : Nat) (hlc : lc < if cb0 then 3 else 2) :
    (tileBotV true cb0 2 lc = tileTopV rb0 cb0 0 lc) ∧
    (tileBotV false cb0 1 lc = tileTopV rb0 cb0 0 lc) := by
  have hv := torus_wire_handoff_V
  simp only [List.all_eq_true, List.mem_cons, List.not_mem_nil, or_false,
    List.mem_range, Bool.and_eq_true, beq_iff_eq] at hv
  have h1 := hv cb0 (by cases cb0 <;> simp) lc hlc
  cases rb0 <;> constructor <;> omega

theorem prev_torus_coord_0 (a : Nat) :
    let e := 3 + 2 * a
    let pc := (0 + e - 1) % e
    (pc < 3 → pc = 2) ∧ (¬ pc < 3 → (pc - 3) % 2 = 1) := by
  have hpc : (0 + (3 + 2 * a) - 1) % (3 + 2 * a) = 2 + 2 * a := by
    rw [show 0 + (3 + 2 * a) - 1 = 2 + 2 * a by omega, Nat.mod_eq_of_lt (by omega)]
  dsimp only
  rw [hpc]
  constructor <;> intro h <;> omega

theorem prev_torus_coord_12 (a c : Nat) (hc0 : c ≠ 0) (hc3 : c < 3) :
    (c + (3 + 2 * a) - 1) % (3 + 2 * a) = c - 1 := by
  have h1 : c + (3 + 2 * a) - 1 = (c - 1) + 1 * (3 + 2 * a) := by omega
  rw [h1, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (by omega)]

theorem prev_torus_coord_ge3_even (a c : Nat) (hc : c < 3 + 2 * a) (hc3 : ¬ c < 3)
    (hmod : (c - 3) % 2 = 0) :
    let pc := (c + (3 + 2 * a) - 1) % (3 + 2 * a)
    (pc < 3 → pc = 2) ∧ (¬ pc < 3 → (pc - 3) % 2 = 1) := by
  have hpc : (c + (3 + 2 * a) - 1) % (3 + 2 * a) = c - 1 := by
    have h1 : c + (3 + 2 * a) - 1 = (c - 1) + 1 * (3 + 2 * a) := by omega
    rw [h1, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (by omega)]
  dsimp only
  rw [hpc]
  constructor
  · intro hlt; omega
  · intro hge
    have : c - 1 - 3 = 2 * ((c - 3) / 2 - 1) + 1 := by
      have hdiv := (Nat.div_add_mod (c - 3) 2).symm
      have hq : 1 ≤ (c - 3) / 2 := by
        by_cases h0 : (c - 3) / 2 = 0
        · simp [h0] at hdiv; omega
        · omega
      omega
    rw [this, Nat.mul_add_mod_self_left]

theorem prev_torus_coord_ge3_odd (a c : Nat) (hc : c < 3 + 2 * a) (hc3 : ¬ c < 3)
    (hmod : (c - 3) % 2 ≠ 0) :
    let pc := (c + (3 + 2 * a) - 1) % (3 + 2 * a)
    ¬ pc < 3 ∧ (pc - 3) % 2 = 0 := by
  have hmod1 : (c - 3) % 2 = 1 := by
    have := Nat.mod_lt (c - 3) (by omega : 0 < 2); omega
  have hpc : (c + (3 + 2 * a) - 1) % (3 + 2 * a) = c - 1 := by
    have h1 : c + (3 + 2 * a) - 1 = (c - 1) + 1 * (3 + 2 * a) := by omega
    rw [h1, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (by omega)]
  dsimp only
  rw [hpc]
  constructor
  · omega
  · have : c - 1 - 3 = 2 * ((c - 3) / 2) + 0 := by
      have hdiv := (Nat.div_add_mod (c - 3) 2).symm
      omega
    rw [this, Nat.mul_add_mod_self_left]

theorem tileRightH_prev_eq (rb0 : Bool) (lr : Nat) (hlr : lr < if rb0 then 3 else 2)
    (b c : Nat) (hc : c < 3 + 2 * b) :
    let (cb0, lc) := torusColBlock c
    let (pcb0, plc) := torusColBlock ((c + (3 + 2 * b) - 1) % (3 + 2 * b))
    tileRightH rb0 pcb0 lr plc = tileLeftH rb0 cb0 lr lc := by
  dsimp only [torusColBlock]
  by_cases hc3 : c < 3
  · by_cases hc0 : c = 0
    · subst hc0
      have hp := prev_torus_coord_0 b
      simp only [hc3, ↓reduceIte]
      by_cases hpc3 : (0 + (3 + 2 * b) - 1) % (3 + 2 * b) < 3
      · rw [hp.1 hpc3]
        simp only [show (2 : Nat) < 3 by omega, ↓reduceIte]
        exact (tileLeftH_seam rb0 true lr hlr).1
      · simp only [hpc3, ↓reduceIte, hp.2 hpc3]
        exact (tileLeftH_seam rb0 true lr hlr).2
    · have hpeq := prev_torus_coord_12 b c hc0 hc3
      have hpc3 : c - 1 < 3 := by omega
      simp only [hc3, hpeq, hpc3, ↓reduceIte]
      have hlc : c = 1 ∨ c = 2 := by omega
      rcases hlc with rfl | rfl <;> rfl
  · by_cases hmod : (c - 3) % 2 = 0
    · have hp := prev_torus_coord_ge3_even b c hc hc3 hmod
      simp only [hc3, hmod, ↓reduceIte]
      by_cases hpc3 : (c + (3 + 2 * b) - 1) % (3 + 2 * b) < 3
      · rw [hp.1 hpc3]
        simp only [show (2 : Nat) < 3 by omega, ↓reduceIte]
        exact (tileLeftH_seam rb0 false lr hlr).1
      · simp only [hpc3, ↓reduceIte, hp.2 hpc3]
        exact (tileLeftH_seam rb0 false lr hlr).2
    · have hmod1 : (c - 3) % 2 = 1 := by
        have := Nat.mod_lt (c - 3) (by omega : 0 < 2); omega
      have hp := prev_torus_coord_ge3_odd b c hc hc3 hmod
      simp only [hc3, hp.1, hp.2, hmod1, ↓reduceIte]
      rfl

theorem tileBotV_prev_eq (cb0 : Bool) (lc : Nat) (hlc : lc < if cb0 then 3 else 2)
    (a r : Nat) (hr : r < 3 + 2 * a) :
    let (rb0, lr) := torusRowBlock r
    let (prb0, plr) := torusRowBlock ((r + (3 + 2 * a) - 1) % (3 + 2 * a))
    tileBotV prb0 cb0 plr lc = tileTopV rb0 cb0 lr lc := by
  dsimp only [torusRowBlock]
  by_cases hr3 : r < 3
  · by_cases hr0 : r = 0
    · subst hr0
      have hp := prev_torus_coord_0 a
      simp only [hr3, ↓reduceIte]
      by_cases hpr3 : (0 + (3 + 2 * a) - 1) % (3 + 2 * a) < 3
      · rw [hp.1 hpr3]
        simp only [show (2 : Nat) < 3 by omega, ↓reduceIte]
        exact (tileTopV_seam true cb0 lc hlc).1
      · simp only [hpr3, ↓reduceIte, hp.2 hpr3]
        exact (tileTopV_seam true cb0 lc hlc).2
    · have hpeq := prev_torus_coord_12 a r hr0 hr3
      have hpr3 : r - 1 < 3 := by omega
      simp only [hr3, hpeq, hpr3, ↓reduceIte]
      have hlr : r = 1 ∨ r = 2 := by omega
      rcases hlr with rfl | rfl <;> rfl
  · by_cases hmod : (r - 3) % 2 = 0
    · have hp := prev_torus_coord_ge3_even a r hr hr3 hmod
      simp only [hr3, hmod, ↓reduceIte]
      by_cases hpr3 : (r + (3 + 2 * a) - 1) % (3 + 2 * a) < 3
      · rw [hp.1 hpr3]
        simp only [show (2 : Nat) < 3 by omega, ↓reduceIte]
        exact (tileTopV_seam false cb0 lc hlc).1
      · simp only [hpr3, ↓reduceIte, hp.2 hpr3]
        exact (tileTopV_seam false cb0 lc hlc).2
    · have hmod1 : (r - 3) % 2 = 1 := by
        have := Nat.mod_lt (r - 3) (by omega : 0 < 2); omega
      have hp := prev_torus_coord_ge3_odd a r hr hr3 hmod
      simp only [hr3, hp.1, hp.2, hmod1, ↓reduceIte]
      rfl

-- Main O2 Theorem: arbitrary (a, b) 2D torus assembly preserves vertex balance EVERYWHERE!
theorem torus_assembly_balanced (a b r c : Nat) (hr : r < 3 + 2 * a) (hc : c < 3 + 2 * b) :
    let d := 3 + 2 * a
    let e := 3 + 2 * b
    checkVertexCols
      [torusEdgeH r ((c + e - 1) % e), torusEdgeH r c,
       torusEdgeV ((r + d - 1) % d) c, torusEdgeV r c] = true := by
  have h25 := torus_all_25_states_valid
  simp only [List.all_eq_true, List.mem_cons, List.not_mem_nil, or_false,
    List.mem_range] at h25
  have hrb_ok : (torusRowBlock r).2 < if (torusRowBlock r).1 then 3 else 2 := by
    unfold torusRowBlock
    split
    · dsimp; omega
    · dsimp; exact Nat.mod_lt _ (by omega)
  have hcb_ok : (torusColBlock c).2 < if (torusColBlock c).1 then 3 else 2 := by
    unfold torusColBlock
    split
    · dsimp; omega
    · dsimp; exact Nat.mod_lt _ (by omega)
  have hL := tileRightH_prev_eq (torusRowBlock r).1 (torusRowBlock r).2 hrb_ok b c hc
  have hT := tileBotV_prev_eq (torusColBlock c).1 (torusColBlock c).2 hcb_ok a r hr
  dsimp only [torusEdgeH, torusEdgeV] at hL hT ⊢
  rw [hL, hT]
  exact h25 (torusRowBlock r).1 (by cases (torusRowBlock r).1 <;> simp)
            (torusColBlock c).1 (by cases (torusColBlock c).1 <;> simp)
            (torusRowBlock r).2 hrb_ok
            (torusColBlock c).2 hcb_ok

-- O2 Class-2 Preservation: outside the 3x3 corner tile internal edges, every torus edge has colour < 4!
theorem torus_assembly_cls2_corner (r c : Nat) :
    (¬ (r < 3 ∧ c < 2) → torusEdgeH r c < 4) ∧
    (¬ (r < 2 ∧ c < 3) → torusEdgeV r c < 4) := by
  have hcls := torus_cls2_confined_corner
  simp only [List.all_eq_true, List.mem_cons, List.not_mem_nil, or_false,
    List.mem_range, Bool.and_eq_true, decide_eq_true_eq] at hcls
  have hrb_ok : (torusRowBlock r).2 < if (torusRowBlock r).1 then 3 else 2 := by
    unfold torusRowBlock; split <;> dsimp; omega; exact Nat.mod_lt _ (by omega)
  have hcb_ok : (torusColBlock c).2 < if (torusColBlock c).1 then 3 else 2 := by
    unfold torusColBlock; split <;> dsimp; omega; exact Nat.mod_lt _ (by omega)
  have hst := hcls (torusRowBlock r).1 (by cases (torusRowBlock r).1 <;> simp)
                   (torusColBlock c).1 (by cases (torusColBlock c).1 <;> simp)
                   (torusRowBlock r).2 hrb_ok
                   (torusColBlock c).2 hcb_ok
  dsimp only [torusEdgeH, torusEdgeV]
  constructor
  · intro hnot
    have hfalse : ¬ (((torusRowBlock r).1 = true ∧ (torusColBlock c).1 = true) ∧ (torusColBlock c).2 < 2) := by
      unfold torusRowBlock torusColBlock
      by_cases hr3 : r < 3 <;> by_cases hc3 : c < 3 <;> simp [hr3, hc3]
      omega
    have hh := hst.1
    simp only [hfalse, ↓reduceIte, decide_eq_true_eq] at hh
    exact hh
  · intro hnot
    have hfalse : ¬ (((torusRowBlock r).1 = true ∧ (torusColBlock c).1 = true) ∧ (torusRowBlock r).2 < 2) := by
      unfold torusRowBlock torusColBlock
      by_cases hr3 : r < 3 <;> by_cases hc3 : c < 3 <;> simp [hr3, hc3]
      omega
    have hv := hst.2
    simp only [hfalse, ↓reduceIte, decide_eq_true_eq] at hv
    exact hv

-- O3: General Chinese Remainder Theorem Graph Isomorphism C_{d*e}(a, b) ≅ C_d □ C_e
-- for ALL coprime d, e >= 3 and ANY a, b with d ∣ a, e ∣ b, Coprime a e, Coprime b d!
def bezout : Nat → Nat → Int × Int
  | 0, _ => (0, 1)
  | a + 1, b =>
    let res := bezout (b % (a + 1)) (a + 1)
    (res.2 - ((b / (a + 1) : Nat) : Int) * res.1, res.1)
termination_by a => a
decreasing_by exact Nat.mod_lt b (Nat.succ_pos a)

theorem bezout_spec : ∀ a b : Nat,
    (a : Int) * (bezout a b).1 + (b : Int) * (bezout a b).2 = ((Nat.gcd a b : Nat) : Int)
  | 0, b => by
    simp [bezout]
  | a + 1, b => by
    unfold bezout
    have ih := bezout_spec (b % (a + 1)) (a + 1)
    have hdiv : b % (a + 1) + (a + 1) * (b / (a + 1)) = b := by
      have := Nat.div_add_mod b (a + 1); omega
    have hgcd : Nat.gcd (a + 1) b = Nat.gcd (b % (a + 1)) (a + 1) := Nat.gcd_rec (a + 1) b
    rw [hgcd, ← ih]
    have hdivI : ((b % (a + 1) : Nat) : Int) = (b : Int) - ((a + 1 : Nat) : Int) * ((b / (a + 1) : Nat) : Int) := by omega
    rw [hdivI]
    simp only [Int.sub_mul]
    have h1 : ((a + 1 : Nat) : Int) * ((bezout (b % (a + 1)) (a + 1)).2 - ((b / (a + 1) : Nat) : Int) * (bezout (b % (a + 1)) (a + 1)).1) =
        ((a + 1 : Nat) : Int) * (bezout (b % (a + 1)) (a + 1)).2 - ((a + 1 : Nat) : Int) * ((b / (a + 1) : Nat) : Int) * (bezout (b % (a + 1)) (a + 1)).1 := by
      rw [Int.mul_sub, Int.mul_assoc]
    rw [h1]
    omega
termination_by a _ => a
decreasing_by exact Nat.mod_lt b (Nat.succ_pos a)

def natInvMod (k m : Nat) : Nat :=
  Int.natAbs ((bezout k m).1 % (m : Int))

theorem natInvMod_spec (k m : Nat) (hm : 2 ≤ m) (hcop : k.Coprime m) :
    (k * natInvMod k m) % m = 1 := by
  have hbez := bezout_spec k m
  have hgcd1 : Nat.gcd k m = 1 := hcop
  rw [hgcd1] at hbez
  have hmne : (m : Int) ≠ 0 := by omega
  have hmpos : (0 : Int) < (m : Int) := by omega
  have hmod1 : 0 ≤ (bezout k m).1 % (m : Int) := Int.emod_nonneg _ hmne
  have hmod2 : (bezout k m).1 % (m : Int) < (m : Int) := Int.emod_lt_of_pos _ hmpos
  have hInv : (natInvMod k m : Int) = (bezout k m).1 % (m : Int) := by
    unfold natInvMod
    exact Int.ofNat_natAbs_of_nonneg hmod1
  have hcong : ((k * natInvMod k m : Nat) : Int) % (m : Int) = (1 : Int) := by
    have hmul : ((k * natInvMod k m : Nat) : Int) = (k : Int) * ((bezout k m).1 % (m : Int)) := by
      rw [← hInv]; omega
    rw [hmul, Int.mul_emod, Int.emod_emod_of_dvd _ (Int.dvd_refl _), ← Int.mul_emod]
    have heq1 : (k : Int) * (bezout k m).1 = 1 - (m : Int) * (bezout k m).2 := by omega
    rw [heq1, Int.sub_emod, Int.mul_emod_right]
    simp only [Int.sub_zero, Int.emod_emod_of_dvd _ (Int.dvd_refl _)]
    exact Int.emod_eq_of_lt (by omega) (by omega)
  have heqNat : ((k * natInvMod k m) % m : Nat) = 1 := by omega
  exact heqNat

def crtMap (d e a b v : Nat) : Nat × Nat :=
  ((v * natInvMod b d) % d, (v * natInvMod a e) % e)

def crtInv (d e a b r c : Nat) : Nat :=
  (r * b + c * a) % (d * e)

theorem sub_dvd_of_mod_eq {u v m : Nat} (hm : u % m = v % m) :
    m ∣ (if u ≥ v then u - v else v - u) := by
  have hu := (Nat.div_add_mod u m).symm
  have hv := (Nat.div_add_mod v m).symm
  by_cases huv : u ≥ v
  · simp only [huv, ↓reduceIte]
    have hq : v / m ≤ u / m := Nat.div_le_div_right huv
    refine ⟨u / m - v / m, ?_⟩
    rw [Nat.mul_sub_left_distrib]
    omega
  · simp only [huv, ↓reduceIte]
    have hvu : v ≥ u := by omega
    have hq : u / m ≤ v / m := Nat.div_le_div_right hvu
    refine ⟨v / m - u / m, ?_⟩
    rw [Nat.mul_sub_left_distrib]
    omega

theorem mod_eq_of_dvd_mul_eq (u v d e : Nat) (hcop : d.Coprime e)
    (hv : v < d * e) (hd : u % d = v % d) (he : u % e = v % e) :
    u % (d * e) = v := by
  have hdvd_d : d ∣ (if u ≥ v then u - v else v - u) := sub_dvd_of_mod_eq hd
  have hdvd_e : e ∣ (if u ≥ v then u - v else v - u) := sub_dvd_of_mod_eq he
  have hmul : d * e ∣ (if u ≥ v then u - v else v - u) :=
    hcop.mul_dvd_of_dvd_of_dvd hdvd_d hdvd_e
  by_cases huv : u ≥ v
  · simp only [huv, ↓reduceIte] at hmul
    rcases hmul with ⟨q, hq⟩
    have : u = v + (d * e) * q := by omega
    rw [this, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hv]
  · simp only [huv, ↓reduceIte] at hmul
    rcases hmul with ⟨q, hq⟩
    rcases q with _ | q'
    · omega
    · have : (d * e) * (q' + 1) ≥ d * e := Nat.le_mul_of_pos_right (d * e) (by omega)
      omega

theorem crt_left_inv (d e a b v : Nat)
    (hd : 3 ≤ d) (he : 3 ≤ e) (hcop : d.Coprime e)
    (hda : d ∣ a) (heb : e ∣ b)
    (hca : a.Coprime e) (hcb : b.Coprime d)
    (hv : v < d * e) :
    let (r, c) := crtMap d e a b v
    crtInv d e a b r c = v := by
  dsimp only [crtMap, crtInv]
  have hbmod : (b * natInvMod b d) % d = 1 := natInvMod_spec b d (by omega) hcb
  have hamod : (a * natInvMod a e) % e = 1 := natInvMod_spec a e (by omega) hca
  have hdvd_a : a % d = 0 := Nat.mod_eq_zero_of_dvd hda
  have hdvd_b : b % e = 0 := Nat.mod_eq_zero_of_dvd heb
  have hud : ((v * natInvMod b d) % d * b + (v * natInvMod a e) % e * a) % d = v % d := by
    rw [Nat.add_mod, Nat.mul_mod ((v * natInvMod a e) % e) a, hdvd_a, Nat.mul_zero,
        Nat.zero_mod, Nat.add_zero, Nat.mod_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod,
        Nat.mul_assoc, Nat.mul_mod v (natInvMod b d * b), Nat.mul_comm (natInvMod b d) b,
        hbmod, Nat.mul_one, Nat.mod_mod]
  have hue : ((v * natInvMod b d) % d * b + (v * natInvMod a e) % e * a) % e = v % e := by
    rw [Nat.add_mod, Nat.mul_mod ((v * natInvMod b d) % d) b, hdvd_b, Nat.mul_zero,
        Nat.zero_mod, Nat.zero_add, Nat.mod_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod,
        Nat.mul_assoc, Nat.mul_mod v (natInvMod a e * a), Nat.mul_comm (natInvMod a e) a,
        hamod, Nat.mul_one, Nat.mod_mod]
  exact mod_eq_of_dvd_mul_eq _ v d e hcop hv hud hue

theorem crt_right_inv (d e a b r c : Nat)
    (hd : 3 ≤ d) (he : 3 ≤ e)
    (hda : d ∣ a) (heb : e ∣ b)
    (hca : a.Coprime e) (hcb : b.Coprime d)
    (hr : r < d) (hc : c < e) :
    crtMap d e a b (crtInv d e a b r c) = (r, c) := by
  dsimp only [crtMap, crtInv]
  have hbmod : (b * natInvMod b d) % d = 1 := natInvMod_spec b d (by omega) hcb
  have hamod : (a * natInvMod a e) % e = 1 := natInvMod_spec a e (by omega) hca
  have hdvd_a : a % d = 0 := Nat.mod_eq_zero_of_dvd hda
  have hdvd_b : b % e = 0 := Nat.mod_eq_zero_of_dvd heb
  have hfst : (((r * b + c * a) % (d * e)) * natInvMod b d) % d = r := by
    have h1 : (((r * b + c * a) % (d * e)) * natInvMod b d) % d = ((r * b + c * a) * natInvMod b d) % d := by
      have : d ∣ d * e := ⟨e, rfl⟩
      rw [Nat.mul_mod, Nat.mod_mod_of_dvd _ this, ← Nat.mul_mod]
    rw [h1, Nat.add_mul, Nat.add_mod, Nat.mul_assoc c a (natInvMod b d),
        Nat.mul_mod c (a * natInvMod b d), Nat.mul_mod a (natInvMod b d), hdvd_a, Nat.zero_mul,
        Nat.zero_mod, Nat.mul_zero, Nat.zero_mod, Nat.add_zero, Nat.mod_mod,
        Nat.mul_assoc r b (natInvMod b d), Nat.mul_mod r (b * natInvMod b d), hbmod, Nat.mul_one,
        Nat.mod_mod, Nat.mod_eq_of_lt hr]
  have hsnd : (((r * b + c * a) % (d * e)) * natInvMod a e) % e = c := by
    have h1 : (((r * b + c * a) % (d * e)) * natInvMod a e) % e = ((r * b + c * a) * natInvMod a e) % e := by
      have : e ∣ d * e := ⟨d, Nat.mul_comm d e⟩
      rw [Nat.mul_mod, Nat.mod_mod_of_dvd _ this, ← Nat.mul_mod]
    rw [h1, Nat.add_mul, Nat.add_mod, Nat.mul_assoc r b (natInvMod a e),
        Nat.mul_mod r (b * natInvMod a e), Nat.mul_mod b (natInvMod a e), hdvd_b, Nat.zero_mul,
        Nat.zero_mod, Nat.mul_zero, Nat.zero_mod, Nat.zero_add, Nat.mod_mod,
        Nat.mul_assoc c a (natInvMod a e), Nat.mul_mod c (a * natInvMod a e), hamod, Nat.mul_one,
        Nat.mod_mod, Nat.mod_eq_of_lt hc]
  exact Prod.ext hfst hsnd

theorem crt_step_morphisms (d e a b v : Nat)
    (hd : 3 ≤ d) (he : 3 ≤ e)
    (hda : d ∣ a) (heb : e ∣ b)
    (hca : a.Coprime e) (hcb : b.Coprime d) :
    crtMap d e a b ((v + b) % (d * e)) = (((crtMap d e a b v).1 + 1) % d, (crtMap d e a b v).2) ∧
    crtMap d e a b ((v + a) % (d * e)) = ((crtMap d e a b v).1, ((crtMap d e a b v).2 + 1) % e) := by
  dsimp only [crtMap]
  have hbmod : (b * natInvMod b d) % d = 1 := natInvMod_spec b d (by omega) hcb
  have hamod : (a * natInvMod a e) % e = 1 := natInvMod_spec a e (by omega) hca
  have hdvd_a : a % d = 0 := Nat.mod_eq_zero_of_dvd hda
  have hdvd_b : b % e = 0 := Nat.mod_eq_zero_of_dvd heb
  have hde_d : d ∣ d * e := ⟨e, rfl⟩
  have hde_e : e ∣ d * e := ⟨d, Nat.mul_comm d e⟩
  constructor
  · apply Prod.ext <;> dsimp only
    · rw [Nat.mul_mod, Nat.mod_mod_of_dvd _ hde_d, ← Nat.mul_mod, Nat.add_mul, Nat.add_mod,
          hbmod, Nat.mod_add_mod]
    · rw [Nat.mul_mod, Nat.mod_mod_of_dvd _ hde_e, ← Nat.mul_mod, Nat.add_mul, Nat.add_mod,
          Nat.mul_mod b (natInvMod a e), hdvd_b, Nat.zero_mul, Nat.zero_mod, Nat.add_zero, Nat.mod_mod]
  · apply Prod.ext <;> dsimp only
    · rw [Nat.mul_mod, Nat.mod_mod_of_dvd _ hde_d, ← Nat.mul_mod, Nat.add_mul, Nat.add_mod,
          Nat.mul_mod a (natInvMod b d), hdvd_a, Nat.zero_mul, Nat.zero_mod, Nat.add_zero, Nat.mod_mod]
    · rw [Nat.mul_mod, Nat.mod_mod_of_dvd _ hde_e, ← Nat.mul_mod, Nat.add_mul, Nat.add_mod,
          hamod, Nat.mod_add_mod]

#print axioms edgeValidBaseClean
#print axioms splice_induction_balanced
#print axioms splice_induction_no_extra_class2
#print axioms torus_assembly_balanced
#print axioms torus_assembly_cls2_corner
#print axioms crt_left_inv
#print axioms crt_right_inv
#print axioms crt_step_morphisms

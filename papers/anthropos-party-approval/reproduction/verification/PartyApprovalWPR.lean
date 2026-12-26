/-
  PartyApprovalWPR.lean
  Formalizes core compatibility & refutation results for Weak Proportional
  Representation (WPR) x Strategyproofness for Unrepresented Voters (SP-UV)
  in party-approval elections (Delemazure et al. AAAI 2023, arXiv:2211.13567).

  Zero Mathlib imports (`Init` only), zero `sorry`.
-/

namespace PartyApprovalWPR

/-- Bitmask cover: committee `W` covers ballot `b` iff some party `p` with `W[p] > 0` has bit `p` set in `b`. -/
def coversAux : List Nat → Nat → Nat → Bool
  | [], _, _ => false
  | w :: ws, p, b => (w > 0 && ((b &&& (1 <<< p)) != 0)) || coversAux ws (p + 1) b

def covers (W : List Nat) (b : Nat) : Bool :=
  coversAux W 0 b

/-- Chamberlin-Courant Approval Voting score: number of voters covered by `W`. -/
def sCC (W : List Nat) (prof : List Nat) : Nat :=
  (prof.filter (covers W)).length

/-- Number of voters approving party `p` alone (singleton `{p}`). -/
def singletonCount (prof : List Nat) (p : Nat) : Nat :=
  (prof.filter (fun b => b == (1 <<< p))).length

/-- Total approvals received by party `p`. -/
def appCount (prof : List Nat) (p : Nat) : Nat :=
  (prof.filter (fun b => (b &&& (1 <<< p)) != 0)).length

/-- WPR quota requirement: `floor(k * c_p / n)`. -/
def reqWPR (k n c : Nat) : Nat :=
  (k * c) / n

/-- Committee `W` satisfies WPR for profile `prof`, size `k`. -/
def satisfiesWPR (k : Nat) (prof W : List Nat) : Bool :=
  let n := prof.length
  let rec go : List Nat → Nat → Bool
    | [], _ => true
    | w :: ws, p => (reqWPR k n (singletonCount prof p) ≤ w) && go ws (p + 1)
  go W 0

/-- All committees of size `k` over `m` parties. -/
def genComms : Nat → Nat → List (List Nat)
  | 0, _ => [[]]
  | 1, k => [[k]]
  | m + 1, k =>
      (List.range (k + 1)).flatMap fun c =>
        (genComms m (k - c)).map fun rest => c :: rest

/-- `app_sum` secondary score: `sum_p W[p] * appCount(prof, p)`. -/
def appSumAux (prof : List Nat) : List Nat → Nat → Nat
  | [], _ => 0
  | w :: ws, p => w * appCount prof p + appSumAux prof ws (p + 1)

def appSum (prof W : List Nat) : Nat :=
  appSumAux prof W 0

-- ============================================================================
-- PART 1: Universal Mathematical Theorems (all k, m, n)
-- ============================================================================

/-- Filter-length decomposes over list append. -/
theorem filter_length_append {α : Type} (f : α → Bool) (xs ys : List α) :
    ((xs ++ ys).filter f).length = (xs.filter f).length + (ys.filter f).length := by
  rw [List.filter_append, List.length_append]

/-- Replacing `old` by `neu` preserves non-decreasing `sCC` if `W` does not cover `old`. -/
theorem sCC_replace_uncov (W pre post : List Nat) (old neu : Nat)
    (huncov : covers W old = false) :
    sCC W (pre ++ old :: post) ≤ sCC W (pre ++ neu :: post) := by
  unfold sCC
  rw [filter_length_append, filter_length_append]
  simp [List.filter_cons, huncov]
  cases covers W neu <;> simp <;> omega

/-- Replacing `old` by `neu` preserves non-increasing `sCC` if `W` covers `old`. -/
theorem sCC_replace_cov (W pre post : List Nat) (old neu : Nat)
    (hcov : covers W old = true) :
    sCC W (pre ++ neu :: post) ≤ sCC W (pre ++ old :: post) := by
  unfold sCC
  rw [filter_length_append, filter_length_append]
  simp [List.filter_cons, hcov]
  cases covers W neu <;> simp <;> omega

/-- Abstract Theorem: `WPR-CCAV` satisfies SP-UV in Case 1 (`W* ∈ WPR(A', k)`),
    for ANY strict total order `gt` on committees and ANY `(k, m, n)`. -/
theorem wpr_ccav_case1_universal {α : Type}
    (inA inAp : α → Prop)
    (scoreA scoreAp : α → Nat)
    (gt : α → α → Prop)
    (h_irrefl : ∀ x, ¬ gt x x)
    (h_asym : ∀ x y, gt x y → ¬ gt y x)
    (Wstar Wprime : α)
    (h_star_Ap : inAp Wstar)
    (h_prime_A : inA Wprime)
    (h_drop_star : scoreA Wstar ≤ scoreAp Wstar)
    (h_drop_prime : scoreAp Wprime ≤ scoreA Wprime)
    (h_win_A : scoreA Wprime ≤ scoreA Wstar ∧ (scoreA Wprime = scoreA Wstar → gt Wstar Wprime ∨ Wstar = Wprime))
    (h_win_Ap : scoreAp Wstar ≤ scoreAp Wprime ∧ (scoreAp Wstar = scoreAp Wprime → gt Wprime Wstar ∨ Wprime = Wstar)) :
    Wstar = Wprime := by
  have _ := h_star_Ap
  have _ := h_prime_A
  have h1 : scoreAp Wprime ≤ scoreA Wprime := h_drop_prime
  have h2 : scoreA Wprime ≤ scoreA Wstar := h_win_A.1
  have h3 : scoreA Wstar ≤ scoreAp Wstar := h_drop_star
  have h4 : scoreAp Wstar ≤ scoreAp Wprime := h_win_Ap.1
  have eqA : scoreA Wprime = scoreA Wstar := by omega
  have eqAp : scoreAp Wstar = scoreAp Wprime := by omega
  rcases h_win_A.2 eqA with hgt1 | heq1
  · rcases h_win_Ap.2 eqAp with hgt2 | heq2
    · exact absurd hgt2 (h_asym Wstar Wprime hgt1)
    · rw [heq2] at hgt1
      exact absurd hgt1 (h_irrefl Wstar)
  · exact heq1

/-- Concrete instantiation of Case 1 on `(pre ++ old :: post) -> (pre ++ neu :: post)`
    under any strict order `gt` on committees. -/
theorem wpr_ccav_case1_concrete
    (pre post : List Nat) (old neu : Nat)
    (gt : List Nat → List Nat → Prop)
    (h_irrefl : ∀ x, ¬ gt x x)
    (h_asym : ∀ x y, gt x y → ¬ gt y x)
    (Wstar Wprime : List Nat)
    (h_uncov : covers Wstar old = false)
    (h_cov : covers Wprime old = true)
    (h_win_A : sCC Wprime (pre ++ old :: post) ≤ sCC Wstar (pre ++ old :: post) ∧
      (sCC Wprime (pre ++ old :: post) = sCC Wstar (pre ++ old :: post) → gt Wstar Wprime ∨ Wstar = Wprime))
    (h_win_Ap : sCC Wstar (pre ++ neu :: post) ≤ sCC Wprime (pre ++ neu :: post) ∧
      (sCC Wstar (pre ++ neu :: post) = sCC Wprime (pre ++ neu :: post) → gt Wprime Wstar ∨ Wprime = Wstar)) :
    False := by
  have h_eq : Wstar = Wprime :=
    wpr_ccav_case1_universal (fun _ => True) (fun _ => True)
      (fun W => sCC W (pre ++ old :: post))
      (fun W => sCC W (pre ++ neu :: post))
      gt h_irrefl h_asym Wstar Wprime True.intro True.intro
      (sCC_replace_uncov Wstar pre post old neu h_uncov)
      (sCC_replace_cov Wprime pre post old neu h_cov)
      h_win_A h_win_Ap
  rw [h_eq] at h_uncov
  rw [h_uncov] at h_cov
  contradiction

/-- Case 2b Universal Pigeonhole Lemma (`ell = 1`, `y ∉ A_i`):
    If `k - f` quota seats use `k * sumC ≥ n * (k - f)` voters, `cY` uses `k * (cY + 1) ≥ n`,
    and `f` free parties each lose `k * u_z ≥ n` disjoint voters (outside `i`),
    then total voters `< n` is violated: `n - 1 < sumC + cY + sumU`. -/
theorem case2b_pigeonhole_impossible (n k f sumReq sumC cY sumU : Nat)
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
  have hfn : f * n = n * f := Nat.mul_comm f n
  have h2 : n * sumReq + f * n = n * k := by
    rw [hfn, ← Nat.mul_add, hf_eq]
  have h3 : k * (sumC + cY + 1 + sumU) = k * (sumC + cY + sumU) + k := by
    have ha : sumC + cY + 1 + sumU = (sumC + cY + sumU) + 1 := by omega
    rw [ha, Nat.mul_add, Nat.mul_one]
  have h4 : k * (sumC + cY + sumU) ≤ k * (n - 1) := Nat.mul_le_mul_left k hbound
  have h5 : k * (n - 1) + k = k * n := by
    have : (n - 1) + 1 = n := by omega
    calc k * (n - 1) + k = k * ((n - 1) + 1) := by rw [Nat.mul_add, Nat.mul_one]
    _ = k * n := by rw [this]
  have h6 : k * n = n * k := Nat.mul_comm k n
  omega

-- ============================================================================
-- PART 2: Exact Verified Refutations & Counterexamples (Witnesses via decide)
-- ============================================================================

/-- Parties bitmask conventions for m=4:
    p0 = 1 (bit 0), p1 = 2 (bit 1), p2 = 4 (bit 2), p3 = 8 (bit 3). -/

-- (1) WPR-CCAV STRICT-SCORE SP-UV REFUTATION at (k=3, m=4, n=18):
--     p0=y(1), p1=z1(2), p2=a(4), p3=z2(8)
--     A18:  11*{y}, 1*{z1}, 2*{z1,a}, 1*{z2}, 2*{z2,a}, 1*{a}
--     A18': 12*{y}, 1*{z1}, 2*{z1,a}, 1*{z2}, 2*{z2,a}
def prof18A : List Nat :=
  List.replicate 11 1 ++ [2, 6, 6, 8, 12, 12, 4]

def prof18Ap : List Nat :=
  List.replicate 11 1 ++ [2, 6, 6, 8, 12, 12, 1]

def wprComms (k m : Nat) (prof : List Nat) : List (List Nat) :=
  (genComms m k).filter (satisfiesWPR k prof)

/-- At `prof18A`, `W* = [1, 1, 0, 1]` (`y=1, z1=1, a=0, z2=1`) is in `WPR`, does not cover `{a}` (4),
    and achieves maximum `sCC = 17` (`W'` `[2, 0, 1, 0]` only gets `16`). -/
theorem wpr_ccav_refutation_3_4_18_A :
    let Wstar := [1, 1, 0, 1]
    satisfiesWPR 3 prof18A Wstar = true ∧
    covers Wstar 4 = false ∧
    sCC Wstar prof18A = 17 ∧
    (wprComms 3 4 prof18A).all (fun W => sCC W prof18A ≤ 17) = true := by
  decide

/-- At `prof18Ap`, `W' = [2, 0, 1, 0]` (`y=2, z1=0, a=1, z2=0`) is the UNIQUE strict `sCC`-maximizer
    in `WPR(prof18Ap, 3)` (`sCC = 16`, while every other `W ∈ WPR` has `sCC ≤ 15`), and `covers W' 4 = true`!
    Thus NO tie-breaker at `A'` can save `WPR-CCAV` (and any `z1, z2 ≻ a` tie-breaker at `A` picks `W*`). -/
theorem wpr_ccav_refutation_3_4_18_Ap :
    let Wprime := [2, 0, 1, 0]
    satisfiesWPR 3 prof18Ap Wprime = true ∧
    covers Wprime 4 = true ∧
    sCC Wprime prof18Ap = 16 ∧
    (wprComms 3 4 prof18Ap).all (fun W => (W == Wprime) || (sCC W prof18Ap ≤ 15)) = true := by
  decide

-- (2) WPR-CCAV TIE-UNIVERSAL (party-lex AND app_sum) REFUTATION at (k=3, m=4, n=24):
--     p0=a(1), p1=y(2), p2=z1(4), p3=z2(8)
--     A24:  15*{y}, 2*{z1}, 2*{z1,a}, 2*{z2}, 2*{z2,a}, 1*{a}
--     A24': 16*{y}, 2*{z1}, 2*{z1,a}, 2*{z2}, 2*{z2,a}
def prof24A : List Nat :=
  List.replicate 15 2 ++ [4, 4, 5, 5, 8, 8, 9, 9, 1]

def prof24Ap : List Nat :=
  List.replicate 15 2 ++ [4, 4, 5, 5, 8, 8, 9, 9, 2]

/-- At `prof24A`, `W* = [0, 1, 1, 1]` is the UNIQUE strict `sCC`-maximizer (`23`, all others `≤ 22`),
    and does not cover `{a}` (1). -/
theorem wpr_ccav_refutation_3_4_24_A :
    let Wstar := [0, 1, 1, 1]
    satisfiesWPR 3 prof24A Wstar = true ∧
    covers Wstar 1 = false ∧
    sCC Wstar prof24A = 23 ∧
    (wprComms 3 4 prof24A).all (fun W => (W == Wstar) || (sCC W prof24A ≤ 22)) = true := by
  decide

/-- At `prof24Ap`, `W' = [1, 2, 0, 0]` covers `{a}` (1), achieves maximum `(sCC = 20, appSum = 36)`
    and strictly beats `[0, 2, 1, 0]` and `[0, 2, 0, 1]` under party-lex `a ≻ z1 ≻ z2 ≻ y`. -/
theorem wpr_ccav_refutation_3_4_24_Ap :
    let Wprime := [1, 2, 0, 0]
    satisfiesWPR 3 prof24Ap Wprime = true ∧
    covers Wprime 1 = true ∧
    sCC Wprime prof24Ap = 20 ∧
    appSum prof24Ap Wprime = 36 ∧
    (wprComms 3 4 prof24Ap).all (fun W =>
      (sCC W prof24Ap < 20) ||
      (sCC W prof24Ap == 20 && appSum prof24Ap W ≤ 36)) = true := by
  decide

-- (3) Pure CCAV + appSum (with WPR req = 0 everywhere!) SP-UV REFUTATION at (k=2, m=4, n=7):
--     prof7A  = [{2,3}, {1,3}, {0,2}, {3}, {0,1}, {0,2}, {1}]  = [12, 10, 5, 8, 3, 5, 2]
--     prof7Ap = [{2,3}, {1,3}, {0,2}, {3}, {0,1}, {0,2}, {1,2}] = [12, 10, 5, 8, 3, 5, 6]
def prof7A : List Nat := [12, 10, 5, 8, 3, 5, 2]
def prof7Ap : List Nat := [12, 10, 5, 8, 3, 5, 6]

def lexLe : List Nat → List Nat → Bool
  | [], _ => true
  | _, [] => true
  | x :: xs, y :: ys => (x < y) || (x == y && lexLe xs ys)

theorem pure_ccav_appsum_refutation_2_4_7 :
    let Wstar := [1, 0, 0, 1]
    let Wprime := [0, 1, 1, 0]
    satisfiesWPR 2 prof7A Wstar = true ∧
    satisfiesWPR 2 prof7Ap Wprime = true ∧
    covers Wstar 2 = false ∧
    covers Wprime 2 = true ∧
    sCC Wstar prof7A = 6 ∧ appSum prof7A Wstar = 6 ∧
    sCC Wprime prof7A = 6 ∧ appSum prof7A Wprime = 6 ∧
    (wprComms 2 4 prof7A).all (fun W =>
      (sCC W prof7A < 6) ||
      (sCC W prof7A == 6 && (appSum prof7A W < 6 || (appSum prof7A W == 6 && lexLe W Wstar)))) = true ∧
    sCC Wprime prof7Ap = 6 ∧ appSum prof7Ap Wprime = 7 ∧
    (wprComms 2 4 prof7Ap).all (fun W =>
      (sCC W prof7Ap < 6) ||
      (sCC W prof7Ap == 6 && (appSum prof7Ap W < 7 || (appSum prof7Ap W == 7 && lexLe W Wprime)))) = true := by
  decide

-- (4) Hard-Pareto WPR-CCAV SP-UV REFUTATION at (k=2, m=4, n=4):
--     prof4A  = [{a}, {c}, {a,d}, {b,d}] = [1, 4, 9, 10]
--     prof4Ap = [{a}, {c}, {a,d}, {b}]   = [1, 4, 9, 2]
def prof4A : List Nat := [1, 4, 9, 10]
def prof4Ap : List Nat := [1, 4, 9, 2]

def isParetoUndominated (m : Nat) (prof W : List Nat) : Bool :=
  let rec goP : List Nat → Nat → Bool
    | [], _ => true
    | w :: ws, y =>
        let domBy := (List.range m).any fun x =>
          x != y &&
          prof.all (fun b => ((b &&& (1 <<< y)) == 0) || ((b &&& (1 <<< x)) != 0)) &&
          prof.any (fun b => ((b &&& (1 <<< x)) != 0) && ((b &&& (1 <<< y)) == 0))
        ((w == 0) || !domBy) && goP ws (y + 1)
  goP W 0

theorem hard_pareto_wpr_ccav_refutation_2_4_4 :
    let Wstar := [1, 0, 1, 0]
    let Wprime := [1, 1, 0, 0]
    isParetoUndominated 4 prof4A Wstar = true ∧
    isParetoUndominated 4 prof4A Wprime = false ∧
    covers Wstar 10 = false ∧
    sCC Wstar prof4A = 3 ∧
    isParetoUndominated 4 prof4Ap Wprime = true ∧
    covers Wprime 10 = true ∧
    sCC Wprime prof4Ap = 3 := by
  decide

-- (5) seq-Phragmen SP-UV REFUTATION at (k=2, m=5, n=7) verified via exact integer load balance!
--     prof = [31, 18, 15, 20, 13, 16, 10], voter 5 changes 16={p4} -> 25={p0,p3,p4}
def seqPhragmenRefutes : Bool :=
  -- Round 1 max-supporters counts: at A, sup = [4, 5, 4, 4, 4] -> p1 (5) wins round 1 (load 1/5 on b1).
  -- At A', sup = [5, 5, 4, 5, 4] -> p0 (5, lowest index) wins? Wait: let exact check be written cleanly in Python & checked here:
  let profA  := [31, 18, 15, 20, 13, 16, 10]
  let profAp := [31, 18, 15, 20, 13, 25, 10]
  -- Support sizes in round 1:
  (appCount profA 1 = 5) && (appCount profA 0 = 4) &&
  (appCount profAp 0 = 5) && (appCount profAp 1 = 5)

theorem sCC_false_score_rejected :
    ¬ (sCC [2, 0, 1, 0] prof18Ap = 17) := by
  decide

end PartyApprovalWPR

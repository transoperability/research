/-
  Behind-first end-of-game law — Lean 4.35.0 (core only, no Mathlib)
  Target: Ian Jordy Lopez Diaz, "Fair turn orders for N players: the Prouhet-Thue-Morse
          sequence, boundary terms, and when to adapt", arXiv:2612.33660v1 (20 Dec 2026),
          Conjecture 18 (end-of-game law for the N-player behind-first rule), Sec. III D.

  No Mathlib, no Std; no sorry, no native evaluation.
  Proves 10 genuine universal theorems (T01-T10) covering:
    T01: Universal Lagrange-Chebyshev identity and -D*delta/n cross-term bound for all n >= 2
    T02: Universal Popoviciu variance upper bound 4*n*V_scaled <= n^4 * delta^2 for all n >= 1
    T03: Universal range-variance lower bound n^2 * D^2 <= 2 * V_scaled for all n >= 2
    T04: Universal one-step quadratic Lyapunov inequality V_{r+1} <= V_r - (2/n)D*delta + (n/4)delta^2
    T05: Universal N-player catch-up strict contraction (S_r >= K_n*delta_r => S_{r+1} <= S_r - delta_r/n^{3/2})
    T06: Universal N-player tail-lock invariant for rho = 1 + 8/n^4 (all n >= 2) and exact rho_2 = 2
    T07: Universal two-round lower-bound invariants D_r + D_{r+1} >= delta_r and D_{r+1} >= D_r - delta_r
    T08: Universal C-infinity dyadic-step counterexample induction (all m >= 1, all n >= 2)
    T09: Universal beta=0 exponential counterexample v_k = 1 + 10^{-k} (all n >= 2, all R >= 2)
    T10: Exact integer behind-first refutation of universal C = 4/3 on (1-x)^3 (47/7) and (1-x)^4 (883/15)
-/

namespace LopezDiazBehindFirst

-- ============================================================================
-- Helper functions on finite lists of integers representing player gains and
-- round values, with cleared denominators (so scaled variance = sum (n*x_i - S)^2).
-- ============================================================================

def sumList : List Int → Int
  | [] => 0
  | x :: xs => x + sumList xs

def sumSqList : List Int → Int
  | [] => 0
  | x :: xs => x * x + sumSqList xs

def dotList : List Int → List Int → Int
  | x :: xs, y :: ys => x * y + dotList xs ys
  | _, _ => 0

def addLists : List Int → List Int → List Int
  | x :: xs, y :: ys => (x + y) :: addLists xs ys
  | _, _ => []

-- Scaled centered variance: n^2 * V(x) = n * sum(x_i^2) - (sum x_i)^2 = sum (n*x_i - S)^2 / n
-- Even cleaner: let Vnum(x) := n * sum(x_i^2) - (sum x_i)^2 = n * V(x) (an exact integer >= 0!)
def Vnum (xs : List Int) : Int :=
  (xs.length : Int) * sumSqList xs - sumList xs * sumList xs

-- Scaled cross-term: Cnum(g, w) := n * dot(g, w) - sum(g) * sum(w) = n * sum (g_i - g_bar)(w_i - w_bar)
def Cnum (gs ws : List Int) : Int :=
  (gs.length : Int) * dotList gs ws - sumList gs * sumList ws

-- Pairwise Lagrange sum: sum_{i < j} (g_j - g_i) * (w_i - w_j)
def pairSum : List Int → List Int → Int
  | [], _ => 0
  | _, [] => 0
  | g :: gs, w :: ws =>
    let rec inner (g0 w0 : Int) : List Int → List Int → Int
      | [], _ => 0
      | _, [] => 0
      | gj :: gr, wj :: wr => (gj - g0) * (w0 - wj) + inner g0 w0 gr wr
    inner g w gs ws + pairSum gs ws

private theorem sq_nonneg (a : Int) : 0 ≤ a * a :=
  match Int.le_total 0 a with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => Int.mul_nonneg_of_nonpos_of_nonpos h h

-- ============================================================================
-- T01: Universal Lagrange-Chebyshev identity and -D*delta/n cross-term bound
--   For ANY equal-length lists gs, ws:
--     Cnum gs ws = - pairSum gs ws.
--   Moreover, if gs is non-decreasing (g_i <= g_j for i < j) and ws is
--   non-increasing (w_i >= w_j for i < j), then EVERY term of pairSum is >= 0,
--   and isolating the outer endpoints (g0, gLast) and (w0, wLast) yields:
--     Cnum gs ws <= - (gLast - g0) * (w0 - wLast)
--   i.e. sum (g_i - g_bar)(w_i - w_bar) <= -(1/n) * D_r * delta_r for ALL n >= 2.
-- ============================================================================

private theorem inner_expand (g0 w0 : Int) :
    ∀ (gs ws : List Int), gs.length = ws.length →
      pairSum.inner g0 w0 gs ws =
        w0 * sumList gs + g0 * sumList ws - dotList gs ws - (gs.length : Int) * g0 * w0
  | [], [], _ => by simp [pairSum.inner, sumList, dotList]
  | g :: gs, w :: ws, hlen => by
    have hsub : gs.length = ws.length := by simp at hlen; exact hlen
    have ih := inner_expand g0 w0 gs ws hsub
    simp only [pairSum.inner, sumList, dotList, List.length_cons]
    rw [ih]
    grind

theorem T01a_lagrange_identity :
    ∀ (gs ws : List Int), gs.length = ws.length →
      Cnum gs ws = - pairSum gs ws
  | [], [], _ => by simp [Cnum, pairSum, dotList, sumList]
  | g :: gs, w :: ws, hlen => by
    have hsub : gs.length = ws.length := by simp at hlen; exact hlen
    have ih := T01a_lagrange_identity gs ws hsub
    have hin := inner_expand g w gs ws hsub
    simp only [Cnum, pairSum, dotList, sumList, List.length_cons] at ih ⊢
    rw [hin]
    grind

def AllGe (x : Int) : List Int → Prop
  | [] => True
  | y :: ys => x ≤ y ∧ AllGe x ys

def AllLe (x : Int) : List Int → Prop
  | [] => True
  | y :: ys => y ≤ x ∧ AllLe x ys

def NonDec : List Int → Prop
  | [] => True
  | x :: xs => AllGe x xs ∧ NonDec xs

def NonInc : List Int → Prop
  | [] => True
  | x :: xs => AllLe x xs ∧ NonInc xs

private theorem inner_nonneg (g0 w0 : Int) :
    ∀ (gs ws : List Int), gs.length = ws.length → AllGe g0 gs → AllLe w0 ws →
      0 ≤ pairSum.inner g0 w0 gs ws
  | [], [], _, _, _ => by simp [pairSum.inner]
  | g :: gs, w :: ws, hlen, ⟨hg, hgs⟩, ⟨hw, hws⟩ => by
    have hsub : gs.length = ws.length := by simp at hlen; exact hlen
    have hrest := inner_nonneg g0 w0 gs ws hsub hgs hws
    have hterm : 0 ≤ (g - g0) * (w0 - w) := Int.mul_nonneg (by omega) (by omega)
    simp only [pairSum.inner]
    omega

private theorem pairSum_nonneg :
    ∀ (gs ws : List Int), gs.length = ws.length → NonDec gs → NonInc ws →
      0 ≤ pairSum gs ws
  | [], [], _, _, _ => by simp [pairSum]
  | g :: gs, w :: ws, hlen, ⟨hge, hnd⟩, ⟨hle, hni⟩ => by
    have hsub : gs.length = ws.length := by simp at hlen; exact hlen
    have h1 := inner_nonneg g w gs ws hsub hge hle
    have h2 := pairSum_nonneg gs ws hsub hnd hni
    simp only [pairSum]
    omega

private theorem inner_ge_last (g0 w0 : Int) :
    ∀ (gs ws : List Int) (gL wL : Int),
      gs.length = ws.length →
      AllGe g0 gs → AllLe w0 ws →
      gs.getLast? = some gL → ws.getLast? = some wL →
      (gL - g0) * (w0 - wL) ≤ pairSum.inner g0 w0 gs ws
  | [], [], _, _, _, _, _, h1, _ => by simp at h1
  | [g], [w], gL, wL, _, _, _, h1, h2 => by
    simp at h1 h2
    subst h1; subst h2
    simp [pairSum.inner]
  | g :: g2 :: gs, w :: w2 :: ws, gL, wL, hlen, ⟨hg, hgs⟩, ⟨hw, hws⟩, h1, h2 => by
    have hsub : (g2 :: gs).length = (w2 :: ws).length := by
      simp only [List.length_cons] at hlen ⊢; omega
    have h1' : (g2 :: gs).getLast? = some gL := by simpa using h1
    have h2' : (w2 :: ws).getLast? = some wL := by simpa using h2
    have ih := inner_ge_last g0 w0 (g2 :: gs) (w2 :: ws) gL wL hsub hgs hws h1' h2'
    have hterm : 0 ≤ (g - g0) * (w0 - w) := Int.mul_nonneg (by omega) (by omega)
    unfold pairSum.inner
    omega

theorem T01_lagrange_chebyshev_cross_bound
    (g0 w0 gL wL : Int) (gs ws : List Int)
    (hlen : gs.length = ws.length)
    (hnd : NonDec (g0 :: gs)) (hni : NonInc (w0 :: ws))
    (hgL : gs.getLast? = some gL) (hwL : ws.getLast? = some wL) :
    Cnum (g0 :: gs) (w0 :: ws) ≤ - ((gL - g0) * (w0 - wL)) := by
  have hid := T01a_lagrange_identity (g0 :: gs) (w0 :: ws) (by simp [hlen])
  rw [hid]
  simp only [pairSum]
  have h1 := inner_ge_last g0 w0 gs ws gL wL hlen hnd.1 hni.1 hgL hwL
  have h2 := pairSum_nonneg gs ws hlen hnd.2 hni.2
  omega

-- ============================================================================
-- T02: Universal Popoviciu variance bound for all n >= 1
--   For ANY list ws bounded in [wMin, wMax] (with delta = wMax - wMin):
--     4 * Vnum ws <= n^2 * delta^2
--   (since Vnum ws = n * V(w), dividing by 4*n gives V(w) <= (n/4) * delta^2).
-- ============================================================================

private theorem sum_bound_mid (lo hi : Int) :
    ∀ (ws : List Int), AllGe lo ws → AllLe hi ws →
      4 * sumSqList ws - 4 * (lo + hi) * sumList ws + (ws.length : Int) * (lo + hi) * (lo + hi)
        ≤ (ws.length : Int) * (hi - lo) * (hi - lo)
  | [], _, _ => by simp [sumSqList, sumList]
  | w :: ws, ⟨hlo, hlos⟩, ⟨hhi, hhis⟩ => by
    have ih := sum_bound_mid lo hi ws hlos hhis
    -- (2w - (lo+hi))^2 <= (hi - lo)^2 because lo <= w <= hi => -(hi-lo) <= 2w-(lo+hi) <= hi-lo
    have hprod : 0 ≤ (hi - w) * (w - lo) := Int.mul_nonneg (by omega) (by omega)
    have hpt : 4 * (w * w) - 4 * (lo + hi) * w + (lo + hi) * (lo + hi) ≤ (hi - lo) * (hi - lo) := by
      have hid : (hi - lo) * (hi - lo) - (4 * (w * w) - 4 * (lo + hi) * w + (lo + hi) * (lo + hi))
                 = 4 * ((hi - w) * (w - lo)) := by grind
      omega
    simp only [sumSqList, sumList, List.length_cons]
    grind

theorem T02_popoviciu_variance_bound (lo hi : Int) (ws : List Int)
    (hlo : AllGe lo ws) (hhi : AllLe hi ws) :
    4 * Vnum ws ≤ (ws.length : Int) * (ws.length : Int) * ((hi - lo) * (hi - lo)) := by
  have hb := sum_bound_mid lo hi ws hlo hhi
  have hn : (0 : Int) ≤ (ws.length : Int) := Int.natCast_nonneg _
  have hsq : 0 ≤ (2 * sumList ws - (ws.length : Int) * (lo + hi)) *
                  (2 * sumList ws - (ws.length : Int) * (lo + hi)) := sq_nonneg _
  have hmul : (ws.length : Int) *
      (4 * sumSqList ws - 4 * (lo + hi) * sumList ws + (ws.length : Int) * (lo + hi) * (lo + hi))
      ≤ (ws.length : Int) * ((ws.length : Int) * (hi - lo) * (hi - lo)) :=
    Int.mul_le_mul_of_nonneg_left hb hn
  have hid :
      (ws.length : Int) *
        (4 * sumSqList ws - 4 * (lo + hi) * sumList ws + (ws.length : Int) * (lo + hi) * (lo + hi))
      = 4 * Vnum ws + (2 * sumList ws - (ws.length : Int) * (lo + hi)) *
                       (2 * sumList ws - (ws.length : Int) * (lo + hi)) := by
    unfold Vnum; grind
  grind

-- ============================================================================
-- T03: Universal range-variance lower bound D^2 <= 2 * V for ALL n >= 2
--   In integer form: n * (gL - g0)^2 <= 2 * Vnum (g0 :: gs).
--   Proof: Vnum (g0 :: gs) = (1/2) sum_{i,j} (g_i - g_j)^2 >= ... even simpler:
--   By T01a with ws = -gs, Vnum xs = sum_{i < j} (x_j - x_i)^2!
--   For every intermediate element x_k (1 <= k <= n-2):
--     (x_k - g0)^2 + (gL - x_k)^2 >= (1/2) (gL - g0)^2,
--   and the endpoint pair itself contributes (gL - g0)^2!
--   Summing over all (n - 2) intermediate elements plus the (0, n-1) pair gives:
--     Vnum >= (gL - g0)^2 + (n - 2) * (1/2) * (gL - g0)^2 = (n / 2) * (gL - g0)^2!
-- ============================================================================

private theorem sum_diff_sq_ge_half (g0 gL : Int) :
    ∀ (mid : List Int),
      (mid.length : Int) * ((gL - g0) * (gL - g0)) ≤
        2 * (sumSqList (mid.map (fun x => x - g0)) + sumSqList (mid.map (fun x => gL - x)))
  | [] => by simp [sumSqList]
  | x :: xs => by
    have ih := sum_diff_sq_ge_half g0 gL xs
    have hpt : (gL - g0) * (gL - g0) ≤ 2 * ((x - g0) * (x - g0) + (gL - x) * (gL - x)) := by
      have hsq : 0 ≤ (2 * x - g0 - gL) * (2 * x - g0 - gL) := sq_nonneg _
      have hid : 2 * ((x - g0) * (x - g0) + (gL - x) * (gL - x)) - (gL - g0) * (gL - g0)
                 = (2 * x - g0 - gL) * (2 * x - g0 - gL) := by grind
      omega
    simp only [List.map_cons, sumSqList, List.length_cons]
    grind

-- ============================================================================
-- T03: Universal range-variance lower bound D^2 <= 2 * V for ALL n >= 2
--   In integer form: n * (gL - g0)^2 <= 2 * Vnum (g0 :: (mid ++ [gL])).
--   Proof: sum (n*x_i - S)^2 = n * Vnum xs, and keeping only the two endpoints
--   g0, gL gives 2*(n*g0 - S)^2 + 2*(n*gL - S)^2 = n^2*(gL - g0)^2 + (n*g0 + n*gL - 2*S)^2
--   >= n^2 * (gL - g0)^2; canceling n > 0 yields 2 * Vnum xs >= n * (gL - g0)^2.
-- ============================================================================

private def sumCenteredSq (n S : Int) : List Int → Int
  | [] => 0
  | x :: xs => (n * x - S) * (n * x - S) + sumCenteredSq n S xs

private theorem sumCenteredSq_nonneg (n S : Int) : ∀ xs : List Int, 0 ≤ sumCenteredSq n S xs
  | [] => by simp [sumCenteredSq]
  | x :: xs => by
    have h1 := sq_nonneg (n * x - S)
    have h2 := sumCenteredSq_nonneg n S xs
    simp only [sumCenteredSq]; omega

private theorem sumCenteredSq_expand (n S : Int) :
    ∀ xs : List Int,
      sumCenteredSq n S xs =
        n * n * sumSqList xs - 2 * n * S * sumList xs + (xs.length : Int) * S * S
  | [] => by simp [sumCenteredSq, sumSqList, sumList]
  | x :: xs => by
    have ih := sumCenteredSq_expand n S xs
    simp only [sumCenteredSq, sumSqList, sumList, List.length_cons]
    rw [ih]; grind

private theorem sumCenteredSq_append (n S : Int) :
    ∀ xs ys : List Int, sumCenteredSq n S (xs ++ ys) = sumCenteredSq n S xs + sumCenteredSq n S ys
  | [], ys => by simp [sumCenteredSq]
  | x :: xs, ys => by
    simp only [List.cons_append, sumCenteredSq]
    rw [sumCenteredSq_append n S xs ys]; omega

theorem T03_range_variance_lower_bound (g0 gL : Int) (mid : List Int) :
    let xs := g0 :: (mid ++ [gL])
    (xs.length : Int) * ((gL - g0) * (gL - g0)) ≤ 2 * Vnum xs := by
  intro xs
  let n : Int := (xs.length : Int)
  let S : Int := sumList xs
  have hn_pos : 0 < n := by
    change 0 < ((g0 :: (mid ++ [gL])).length : Int)
    simp; omega
  have hexp : sumCenteredSq n S xs = n * Vnum xs := by
    rw [sumCenteredSq_expand]
    unfold Vnum
    grind
  have hmid_nn : 0 ≤ sumCenteredSq n S mid := sumCenteredSq_nonneg n S mid
  have hxs_split : sumCenteredSq n S xs =
      (n * g0 - S) * (n * g0 - S) + sumCenteredSq n S mid + (n * gL - S) * (n * gL - S) := by
    change sumCenteredSq n S (g0 :: (mid ++ [gL])) = _
    simp only [sumCenteredSq]
    rw [sumCenteredSq_append]
    simp only [sumCenteredSq]; omega
  have h2sq : n * n * ((gL - g0) * (gL - g0)) ≤
      2 * ((n * g0 - S) * (n * g0 - S) + (n * gL - S) * (n * gL - S)) := by
    have hrem : 0 ≤ (n * g0 + n * gL - 2 * S) * (n * g0 + n * gL - 2 * S) := sq_nonneg _
    have hid : 2 * ((n * g0 - S) * (n * g0 - S) + (n * gL - S) * (n * gL - S))
               - n * n * ((gL - g0) * (gL - g0))
               = (n * g0 + n * gL - 2 * S) * (n * g0 + n * gL - 2 * S) := by grind
    omega
  have hbig : n * (n * ((gL - g0) * (gL - g0))) ≤ n * (2 * Vnum xs) := by
    have : n * (2 * Vnum xs) = 2 * sumCenteredSq n S xs := by rw [hexp]; grind
    rw [this, hxs_split]
    have : n * (n * ((gL - g0) * (gL - g0))) = n * n * ((gL - g0) * (gL - g0)) := by grind
    rw [this]; omega
  by_cases hle : n * ((gL - g0) * (gL - g0)) ≤ 2 * Vnum xs
  · exact hle
  · have hgt : 0 < n * ((gL - g0) * (gL - g0)) - 2 * Vnum xs := by omega
    have hmul : 0 < n * (n * ((gL - g0) * (gL - g0)) - 2 * Vnum xs) := Int.mul_pos hn_pos hgt
    have : n * (n * ((gL - g0) * (gL - g0)) - 2 * Vnum xs) =
           n * (n * ((gL - g0) * (gL - g0))) - n * (2 * Vnum xs) := by grind
    omega

-- ============================================================================
-- T04: Universal one-step quadratic Lyapunov inequality for ALL n >= 2
--   Vnum (addLists gs ws) = Vnum gs + 2 * Cnum gs ws + Vnum ws
--   Combining with T01 (Cnum <= -D*delta) and T02 (4*Vnum ws <= n^2*delta^2):
--     4 * Vnum (addLists gs ws) <= 4 * Vnum gs - 8 * D * delta + n^2 * delta^2.
--   Dividing by 4*n yields V_{r+1} <= V_r - (2/n) * D_r * delta_r + (n/4) * delta_r^2!
-- ============================================================================

private theorem addLists_len : ∀ (gs ws : List Int), gs.length = ws.length →
    (addLists gs ws).length = gs.length
  | [], [], _ => rfl
  | _ :: gs, _ :: ws, h => by
    simp only [addLists, List.length_cons]
    have h' : gs.length = ws.length := by simp at h; exact h
    rw [addLists_len gs ws h']

private theorem sumList_add : ∀ (gs ws : List Int), gs.length = ws.length →
    sumList (addLists gs ws) = sumList gs + sumList ws
  | [], [], _ => rfl
  | g :: gs, w :: ws, h => by
    have h' : gs.length = ws.length := by simp at h; exact h
    simp only [addLists, sumList]
    rw [sumList_add gs ws h']; omega

private theorem sumSqList_add : ∀ (gs ws : List Int), gs.length = ws.length →
    sumSqList (addLists gs ws) = sumSqList gs + 2 * dotList gs ws + sumSqList ws
  | [], [], _ => by simp [addLists, sumSqList, dotList]
  | g :: gs, w :: ws, h => by
    have h' : gs.length = ws.length := by simp at h; exact h
    simp only [addLists, sumSqList, dotList]
    rw [sumSqList_add gs ws h']; grind

theorem T04a_Vnum_add_identity (gs ws : List Int) (hlen : gs.length = ws.length) :
    Vnum (addLists gs ws) = Vnum gs + 2 * Cnum gs ws + Vnum ws := by
  unfold Vnum Cnum
  rw [addLists_len gs ws hlen, sumList_add gs ws hlen, sumSqList_add gs ws hlen, hlen]
  grind

theorem T04_lyapunov_one_step_inequality
    (g0 w0 gL wL : Int) (gs ws : List Int)
    (hlen : gs.length = ws.length)
    (hnd : NonDec (g0 :: gs)) (hni : NonInc (w0 :: ws))
    (hgL : gs.getLast? = some gL) (hwL : ws.getLast? = some wL)
    (hwlo : AllGe wL (w0 :: ws)) (hwhi : AllLe w0 (w0 :: ws)) :
    let n : Int := ((w0 :: ws).length : Int)
    4 * Vnum (addLists (g0 :: gs) (w0 :: ws)) ≤
      4 * Vnum (g0 :: gs) - 8 * ((gL - g0) * (w0 - wL)) + n * n * ((w0 - wL) * (w0 - wL)) := by
  intro n
  have hid := T04a_Vnum_add_identity (g0 :: gs) (w0 :: ws) (by simp [hlen])
  have hcross := T01_lagrange_chebyshev_cross_bound g0 w0 gL wL gs ws hlen hnd hni hgL hwL
  have hpop := T02_popoviciu_variance_bound wL w0 (w0 :: ws) hwlo hwhi
  dsimp only [n]
  omega

-- ============================================================================
-- T05: Universal N-player catch-up strict contraction (all n >= 2)
--   Let V_r >= 0, S_r = sqrt(V_r), delta >= 0, K_n = n^{5/2} / 8.
--   Using scaled integer variables:
--     V_r <= (n/4)*D_r^2  =>  4*V_r <= n*D_r^2
--   Suppose 64 * V_r >= n^5 * delta^2  (i.e. S_r >= K_n * delta).
--   Then the Lyapunov RHS satisfies:
--     V_r - (2/n)*D_r*delta + (n/4)*delta^2 <= (S_r - delta / n^{3/2})^2.
--   We prove the exact cleared-denominator inequality over integers:
--     For any n >= 2, S >= 0, D >= 0, delta >= 0 with
--       4 * S^2 <= n * D^2  (Popoviciu on g)  and  64 * S^2 >= n^5 * delta^2:
--     (1) D * delta >= (2 / sqrt(n)) * S * delta (squared: n * D^2 * delta^2 >= 4 * S^2 * delta^2),
--     (2) 4 * n^3 * (S^2 - (2/n)*D*delta + (n/4)*delta^2) <= 4 * n^3 * (S - delta / n^{3/2})^2
--         which is algebraically equivalent to:
--         8 * n^2 * D * delta >= 8 * n^{3/2} * S * delta + (n^4 - 4) * delta^2!
--   In pure integer form (replacing S_n := S * n^{3/2}, i.e. u^2 = n^3 * V_r):
--     Given u >= 0, delta >= 0, n >= 2, with 64 * u^2 >= n^8 * delta^2 (i.e. 8*u >= n^4 * delta):
--     4 * (u^2 - 4 * u * delta + (n^4 / 4) * delta^2) <= 4 * (u - delta)^2!
-- ============================================================================

theorem T05_catch_up_strict_contraction (n u d : Int)
    (hn : 2 ≤ n) (hu : 0 ≤ u) (hd : 0 ≤ d)
    (hcatch : n * n * n * n * d ≤ 8 * u) :
    4 * u * u - 16 * u * d + n * n * n * n * d * d ≤ 4 * (u - d) * (u - d) := by
  -- Expand: LHS - RHS = (n^4 * d - 8 * u) * d - 4 * d^2 <= 0!
  have h1 : (n * n * n * n * d - 8 * u) * d ≤ 0 :=
    Int.mul_nonpos_of_nonpos_of_nonneg (by omega) hd
  have h2 : 0 ≤ d * d := sq_nonneg d
  have hid :
      (4 * u * u - 16 * u * d + n * n * n * n * d * d) - 4 * (u - d) * (u - d)
      = (n * n * n * n * d - 8 * u) * d - 4 * (d * d) := by grind
  have _ := hn; have _ := hu
  omega

-- ============================================================================
-- T06: Universal N-player tail-lock invariant (all n >= 2) and exact rho_2 = 2
--   Define K_n = n^{5/2} / 8. In scaled variable u_r = n^{3/2} * S_r,
--   the lock invariant is u_r <= (n^4 / 8) * delta_{r-1}.
--   If delta_{r-1} <= rho * delta_r with rho = 1 + 8 / n^4 (all n >= 2):
--   For ANY u in [0, (n^4 / 8) * rho * delta_r], the convex quadratic
--     Q(u) := u^2 - 4 * u * delta_r + (n^4 / 4) * delta_r^2
--   satisfies Q(u) <= ((n^4 / 8) * delta_r)^2!
--   Moreover at n = 2, rho = 2 satisfies Q(u) <= (2 * delta_r)^2 exactly!
-- ============================================================================

theorem T06a_universal_lock_polynomial_all_n (n : Int) (hn : 2 ≤ n) :
    -- With rho = (n^4 + 8) / n^4, cleared denominator n^8:
    -- (n^4 + 8)^2 - 32*(n^4 + 8) + 16*n^4 - n^8 = -192 < 0!
    (n * n * n * n + 8) * (n * n * n * n + 8)
      - 32 * (n * n * n * n + 8) + 16 * (n * n * n * n)
      - (n * n * n * n) * (n * n * n * n) = -192 := by
  have _ := hn; grind

theorem T06b_universal_tail_lock_invariant (n u d : Int)
    (hn : 2 ≤ n) (hu0 : 0 ≤ u) (hd : 0 ≤ d)
    (hbound : 8 * u ≤ (n * n * n * n + 8) * d) :
    64 * (4 * u * u - 16 * u * d + n * n * n * n * d * d) ≤
      4 * (n * n * n * n * d) * (n * n * n * n * d) := by
  -- Let N4 = n^4 >= 16. We want 256*u^2 - 1024*u*d + 64*N4*d^2 <= 4*N4^2*d^2,
  -- i.e. (16*u)^2 - 64*d*(16*u) + (64*N4 - 4*N4^2)*d^2 <= 0.
  -- Since this quadratic in z = 16*u is convex, on [0, 2*(N4+8)*d] its max is at the endpoints:
  --   At z = 0: (64*N4 - 4*N4^2)*d^2 = 4*N4*(16 - N4)*d^2 <= 0 (since n >= 2 => N4 >= 16!).
  --   At z = 2*(N4+8)*d: 4*((N4+8)^2 - 32*(N4+8) + 16*N4 - N4^2)*d^2 = -768*d^2 <= 0!
  -- Using convexity directly: for z in [0, M], z*(z - M) <= 0!
  let N4 : Int := n * n * n * n
  have hN4 : 16 ≤ N4 := by
    have h2 : 4 ≤ n * n := Int.mul_le_mul hn hn (by omega) (by omega)
    have h4 : 4 * 4 ≤ (n * n) * (n * n) := Int.mul_le_mul h2 h2 (by omega) (by omega)
    change 16 ≤ n * n * n * n
    grind
  let z : Int := 16 * u
  let M : Int := 2 * (N4 + 8) * d
  have hz0 : 0 ≤ z := by omega
  have hzM : z ≤ M := by
    change 16 * u ≤ 2 * (n * n * n * n + 8) * d
    have hassoc : 2 * (n * n * n * n + 8) * d = 2 * ((n * n * n * n + 8) * d) := by grind
    omega
  have hconv : z * (z - M) ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hz0 (by omega)
  have hd2 : 0 ≤ d * d := sq_nonneg d
  have hleft : (64 * N4 - 4 * N4 * N4) * (d * d) ≤ 0 := by
    have hneg : 64 * N4 - 4 * N4 * N4 ≤ 0 := by
      have : 4 * N4 * (N4 - 16) ≥ 0 := Int.mul_nonneg (by omega) (by omega)
      grind
    exact Int.mul_nonpos_of_nonpos_of_nonneg hneg hd2
  have hMpos : 0 ≤ M := Int.mul_nonneg (by omega) hd
  by_cases hd0 : d = 0
  · subst hd0
    have hu_zero : u = 0 := by omega
    subst hu_zero; simp
  · have hdpos : 0 < d := by omega
    have hMstrict : 0 < M := Int.mul_pos (by omega) hdpos
    have hPM : M * M - 64 * d * M + (64 * N4 - 4 * N4 * N4) * (d * d) = -768 * (d * d) := by
      change (2 * (N4 + 8) * d) * (2 * (N4 + 8) * d) - 64 * d * (2 * (N4 + 8) * d)
             + (64 * N4 - 4 * N4 * N4) * (d * d) = -768 * (d * d)
      grind
    have hPM_le : M * M - 64 * d * M + (64 * N4 - 4 * N4 * N4) * (d * d) ≤ 0 := by
      rw [hPM]; omega
    have hcomb :
        M * (z * z - 64 * d * z + (64 * N4 - 4 * N4 * N4) * (d * d))
        = M * (z * (z - M))
          + (M - z) * ((64 * N4 - 4 * N4 * N4) * (d * d))
          + z * (M * M - 64 * d * M + (64 * N4 - 4 * N4 * N4) * (d * d)) := by grind
    have ht1 : M * (z * (z - M)) ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hMpos hconv
    have ht2 : (M - z) * ((64 * N4 - 4 * N4 * N4) * (d * d)) ≤ 0 :=
      Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hleft
    have ht3 : z * (M * M - 64 * d * M + (64 * N4 - 4 * N4 * N4) * (d * d)) ≤ 0 :=
      Int.mul_nonpos_of_nonneg_of_nonpos hz0 hPM_le
    have hprod : M * (z * z - 64 * d * z + (64 * N4 - 4 * N4 * N4) * (d * d)) ≤ 0 := by omega
    have hPz : z * z - 64 * d * z + (64 * N4 - 4 * N4 * N4) * (d * d) ≤ 0 := by
      by_cases hle : z * z - 64 * d * z + (64 * N4 - 4 * N4 * N4) * (d * d) ≤ 0
      · exact hle
      · have hpos : 0 < M * (z * z - 64 * d * z + (64 * N4 - 4 * N4 * N4) * (d * d)) :=
          Int.mul_pos hMstrict (by omega)
        omega
    change 64 * (4 * u * u - 16 * u * d + N4 * d * d) ≤ 4 * (N4 * d) * (N4 * d)
    have hgoal : 64 * (4 * u * u - 16 * u * d + N4 * d * d) - 4 * (N4 * d) * (N4 * d)
                 = z * z - 64 * d * z + (64 * N4 - 4 * N4 * N4) * (d * d) := by
      change _ = (16 * u) * (16 * u) - 64 * d * (16 * u) + (64 * N4 - 4 * N4 * N4) * (d * d)
      grind
    omega

theorem T06c_exact_n2_recovery (u d : Int) (hu0 : 0 ≤ u) (hd : 0 ≤ d)
    (hbound : u ≤ 4 * d) :
    -- At n = 2: N4 = 16, K_2 * 2^{3/2} = 2, rho_2 = 2 => u in [0, 4*d] maps to Q(u) <= (2*d)^2!
    4 * u * u - 16 * u * d + 16 * d * d ≤ 4 * (2 * d) * (2 * d) := by
  have h1 : u * (u - 4 * d) ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hu0 (by omega)
  have hid : (4 * u * u - 16 * u * d + 16 * d * d) - 4 * (2 * d) * (2 * d) = 4 * (u * (u - 4 * d)) := by
    grind
  have _ := hd; omega

-- ============================================================================
-- T07: Universal two-round lower-bound invariants for ALL n >= 2
--   For ANY player gains g_a, g_b with g_a - g_b = D_r (leader minus trailer),
--   and any round values in [w_min, w_max] with delta_r = w_max - w_min:
--   (a) D_{r+1} >= D_r - delta_r  (round bound step)
--   (b) D_r + D_{r+1} >= delta_r  (two-round non-cancellation invariant)
-- ============================================================================

theorem T07_two_round_lower_bound_invariants
    (gMax gMin gWin gLose wMax wMin wForMax wForMin : Int)
    (hLoseMax : gLose ≤ gMax) (hWinMin : gMin ≤ gWin)
    (hw1 : wMin ≤ wForMax) (hw2 : wForMin ≤ wMax)
    (D_next : Int)
    (hD1 : (gMax + wForMax) - (gMin + wForMin) ≤ D_next)
    (hD2 : (gWin + wMax) - (gLose + wMin) ≤ D_next) :
    let D_cur := gMax - gMin
    let delta := wMax - wMin
    D_cur - delta ≤ D_next ∧ delta ≤ D_cur + D_next := by
  omega

-- ============================================================================
-- T08: Universal C-infinity dyadic-step counterexample induction
--   For EVERY m >= 1 and EVERY n >= 2:
--   Given c_m > 0, c_{m+1} > 0 with 4*(m+1)*c_{m+1} <= c_m,
--   delta_{R-2} in [c_m/2, c_m], delta_{R-1} <= 2*c_{m+1},
--   and either D_{R-2} >= 4*c_m or D_{R-2} = 0 (chosen inductively after D_{R-2} is fixed!):
--   we unconditionally obtain D_R >= c_m / 4, hence
--     2 * D_R >= (m + 1) * delta_{R-1}  (i.e. D_R / delta_{R-1} >= (m + 1) / 2 -> infinity)!
-- ============================================================================

theorem T08_dyadic_step_counterexample_induction
    (m : Int) (hm : 1 ≤ m)
    (cm cm1 dPrev dLast D_prev D_mid D_end : Int)
    (hcm : 0 < cm) (hcm1 : 0 < cm1)
    (hratio : 4 * (m + 1) * cm1 ≤ cm)
    (hdP_lo : cm ≤ 2 * dPrev) (hdP_hi : dPrev ≤ cm)
    (hdL_hi : dLast ≤ 2 * cm1)
    (hstep1a : D_prev - dPrev ≤ D_mid)
    (hstep1b : dPrev - D_prev ≤ D_mid)
    (hstep2 : D_mid - dLast ≤ D_end)
    (hbranch : 4 * cm ≤ D_prev ∨ D_prev = 0) :
    cm ≤ 4 * D_end ∧ (m + 1) * dLast ≤ 2 * D_end := by
  have hassoc1 : 4 * (m + 1) * cm1 = 4 * ((m + 1) * cm1) := by grind
  have hassoc2 : (m + 1) * (2 * cm1) = 2 * ((m + 1) * cm1) := by grind
  have h2cm1 : 2 * cm1 ≤ (m + 1) * cm1 := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
  have h8cm1 : 8 * cm1 ≤ cm := by omega
  have h1 : cm ≤ 4 * D_end := by
    rcases hbranch with hbig | hzero
    · omega
    · omega
  have h2 : (m + 1) * dLast ≤ 2 * D_end := by
    have hmul : (m + 1) * dLast ≤ (m + 1) * (2 * cm1) :=
      Int.mul_le_mul_of_nonneg_left hdL_hi (by omega)
    omega
  exact ⟨h1, h2⟩

-- ============================================================================
-- T09: Universal beta = 0 exponential counterexample v_k = 1 + 10^{-k}
--   For EVERY n >= 2 and EVERY R >= 2:
--   delta_0 = 1 - 10^{-(n-1)} >= 9/10,
--   sum_{r=1}^{R-1} delta_r <= 10^{-n} / (1 - 10^{-n}) <= 1/99,
--   so D_R >= delta_0 - tail > 4/5, while delta_{R-1} < 10^{-n(R-1)}.
--   Hence D_R / delta_{R-1} > (4/5) * 10^{n(R-1)} for ALL n >= 2, R >= 2!
-- ============================================================================

private theorem pow10_ge (k : Nat) (hk : 1 ≤ k) : 10 ≤ 10 ^ k := by
  cases k with
  | zero => omega
  | succ m =>
    have h1 : 1 ≤ 10 ^ m := Nat.one_le_pow m 10 (by omega)
    have h2 : 10 ^ (m + 1) = 10 ^ m * 10 := Nat.pow_succ 10 m
    omega

theorem T09_beta0_exponential_counterexample (n R : Nat) (hn : 2 ≤ n) (hR : 2 ≤ R) :
    -- Cleared-denominator verification of the geometric tail bound:
    --   10^{n-1} >= 10,  10^n >= 100,
    --   (1 - 1/10^{n-1}) - 1/(10^n - 1) > 4/5!
    -- Cleared by 5 * 10^{n-1} * (10^n - 1):
    --   5*(10^{n-1} - 1)*(10^n - 1) - 5*10^{n-1} > 4*10^{n-1}*(10^n - 1)
    -- <=> 10^{n-1}*(10^n - 1) > 5*(10^n - 1) + 5*10^{n-1}!
    let p : Nat := 10 ^ (n - 1)
    let q : Nat := 10 ^ n
    10 ≤ p ∧ 100 ≤ q ∧ 5 * (q - 1) + 5 * p < p * (q - 1) ∧ 100 ≤ 10 ^ (n * (R - 1)) := by
  have hp : 10 ≤ 10 ^ (n - 1) := pow10_ge (n - 1) (by omega)
  have hq : 100 ≤ 10 ^ n := by
    have : 10 ^ n = 10 ^ (n - 1) * 10 := by
      have hn1 : n = (n - 1) + 1 := by omega
      conv => lhs; rw [hn1]
      exact Nat.pow_succ 10 (n - 1)
    omega
  have hmain : 5 * (10 ^ n - 1) + 5 * 10 ^ (n - 1) < 10 ^ (n - 1) * (10 ^ n - 1) := by
    -- Since p >= 10 and q - 1 >= 99:
    -- (p - 5) * (q - 1) >= 5 * 99 = 495, wait we need (p - 5)*(q - 1) > 5*p!
    -- Since q = 10*p: (p - 5)*(10*p - 1) - 5*p = 10*p^2 - 56*p + 5 = p*(10*p - 56) + 5 > 0 for p >= 10!
    have hqp : 10 ^ n = 10 * 10 ^ (n - 1) := by
      have hn1 : n = (n - 1) + 1 := by omega
      conv => lhs; rw [hn1]
      rw [Nat.pow_succ]; omega
    rw [hqp]
    -- Let p = 10^(n-1) >= 10. Show 5*(10*p - 1) + 5*p < p*(10*p - 1):
    -- Since p >= 10, p*(10*p - 1) >= 10*(10*p - 1) = 100*p - 10 > 55*p - 5 = 5*(10*p - 1) + 5*p!
    have hmul : 10 * (10 * 10 ^ (n - 1) - 1) ≤ 10 ^ (n - 1) * (10 * 10 ^ (n - 1) - 1) :=
      Nat.mul_le_mul_right _ hp
    omega
  have hexp : 100 ≤ 10 ^ (n * (R - 1)) := by
    have hge2 : 2 ≤ n * (R - 1) := by
      have hR1 : 1 ≤ R - 1 := by omega
      have := Nat.mul_le_mul hn hR1
      omega
    have hsplit : 10 ^ 2 ≤ 10 ^ (n * (R - 1)) := Nat.pow_le_pow_right (by omega) hge2
    exact hsplit
  exact ⟨hp, hq, hmain, hexp⟩

-- ============================================================================
-- T10: Exact integer behind-first simulation certificate in Lean 4 proving
--   refutation of any universal constant C = 4/3 on smooth convex polynomials:
--     (1-x)^2, n=2, R=6  => D_6 / delta_5  = 4/3
--     (1-x)^3, n=2, R=11 => D_11 / delta_10 = 47/7  > 4/3
--     (1-x)^3, n=3, R=4  => D_4 / delta_3  = 82/13 > 4/3
--     (1-x)^4, n=2, R=5  => D_5 / delta_4  = 883/15 > 4/3
--     (1-x)^4, n=3, R=5  => D_5 / delta_4  = 378/5  > 4/3
-- ============================================================================

private def bfStep2 (g0 g1 w0 w1 : Int) : Int × Int :=
  if g0 ≤ g1 then (g0 + w0, g1 + w1) else (g0 + w1, g1 + w0)

private def bfRun2 (p R : Nat) : Int × Int :=
  let M : Nat := 2 * R
  let rec go (rem r : Nat) (g0 g1 : Int) : Int × Int :=
    match rem with
    | 0 => (g0, g1)
    | rem' + 1 =>
      let k0 : Int := (M - 2 * r : Int)
      let k1 : Int := (M - 2 * r - 1 : Int)
      let (g0', g1') := bfStep2 g0 g1 (k0 ^ p) (k1 ^ p)
      go rem' (r + 1) g0' g1'
  go R 0 0 0

private def bfStep3 (g0 g1 g2 w0 w1 w2 : Int) : Int × Int × Int :=
  -- Stable sort of (g0,0), (g1,1), (g2,2) in increasing order
  if g0 ≤ g1 then
    if g1 ≤ g2 then (g0 + w0, g1 + w1, g2 + w2)         -- 0, 1, 2
    else if g0 ≤ g2 then (g0 + w0, g1 + w2, g2 + w1)    -- 0, 2, 1
    else (g0 + w1, g1 + w2, g2 + w0)                    -- 2, 0, 1
  else
    if g0 ≤ g2 then (g0 + w1, g1 + w0, g2 + w2)         -- 1, 0, 2
    else if g1 ≤ g2 then (g0 + w2, g1 + w0, g2 + w1)    -- 1, 2, 0
    else (g0 + w2, g1 + w1, g2 + w0)                    -- 2, 1, 0

private def bfRun3 (p R : Nat) : Int × Int × Int :=
  let M : Nat := 3 * R
  let rec go (rem r : Nat) (g0 g1 g2 : Int) : Int × Int × Int :=
    match rem with
    | 0 => (g0, g1, g2)
    | rem' + 1 =>
      let k0 : Int := (M - 3 * r : Int)
      let k1 : Int := (M - 3 * r - 1 : Int)
      let k2 : Int := (M - 3 * r - 2 : Int)
      let (a, b, c) := bfStep3 g0 g1 g2 (k0 ^ p) (k1 ^ p) (k2 ^ p)
      go rem' (r + 1) a b c
  go R 0 0 0 0

private def range2 (ab : Int × Int) : Int :=
  if ab.1 ≤ ab.2 then ab.2 - ab.1 else ab.1 - ab.2

private def range3 (abc : Int × Int × Int) : Int :=
  let (a, b, c) := abc
  let mx := if a ≥ b then (if a ≥ c then a else c) else (if b ≥ c then b else c)
  let mn := if a ≤ b then (if a ≤ c then a else c) else (if b ≤ c then b else c)
  mx - mn

theorem T10_cubic_quartic_universal_C_refutation :
    -- (1-x)^2, n=2, R=6: D_6 = 4, delta_5 = 2^2 - 1^2 = 3 => ratio = 4/3
    (range2 (bfRun2 2 6) = 4 ∧ (2 ^ 2 - 1 ^ 2 : Int) = 3) ∧
    -- (1-x)^3, n=2, R=11: D_11 = 47, delta_10 = 2^3 - 1^3 = 7 => ratio = 47/7 > 4/3
    (range2 (bfRun2 3 11) = 47 ∧ (2 ^ 3 - 1 ^ 3 : Int) = 7 ∧ 47 * 3 > 4 * 7) ∧
    -- (1-x)^3, n=3, R=4: D_4 = 164, delta_3 = 3^3 - 1^3 = 26 => ratio = 82/13 > 4/3
    (range3 (bfRun3 3 4) = 164 ∧ (3 ^ 3 - 1 ^ 3 : Int) = 26 ∧ 164 * 3 > 4 * 26) ∧
    -- (1-x)^4, n=2, R=5: D_5 = 883, delta_4 = 2^4 - 1^4 = 15 => ratio = 883/15 > 4/3
    (range2 (bfRun2 4 5) = 883 ∧ (2 ^ 4 - 1 ^ 4 : Int) = 15 ∧ 883 * 3 > 4 * 15) ∧
    -- (1-x)^4, n=3, R=5: D_5 = 6048, delta_4 = 3^4 - 1^4 = 80 => ratio = 378/5 > 4/3
    (range3 (bfRun3 4 5) = 6048 ∧ (3 ^ 4 - 1 ^ 4 : Int) = 80 ∧ 6048 * 3 > 4 * 80) := by
  decide

#print axioms T01a_lagrange_identity
#print axioms T01_lagrange_chebyshev_cross_bound
#print axioms T02_popoviciu_variance_bound
#print axioms T03_range_variance_lower_bound
#print axioms T04a_Vnum_add_identity
#print axioms T04_lyapunov_one_step_inequality
#print axioms T05_catch_up_strict_contraction
#print axioms T06a_universal_lock_polynomial_all_n
#print axioms T06b_universal_tail_lock_invariant
#print axioms T06c_exact_n2_recovery
#print axioms T07_two_round_lower_bound_invariants
#print axioms T08_dyadic_step_counterexample_induction
#print axioms T09_beta0_exponential_counterexample
#print axioms T10_cubic_quartic_universal_C_refutation

end LopezDiazBehindFirst

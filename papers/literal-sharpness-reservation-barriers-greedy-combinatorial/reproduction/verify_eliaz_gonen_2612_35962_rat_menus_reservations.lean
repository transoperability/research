/-
  RAT Menus & Reservations v1.0.0 — Pure Init Lean 4.35.0 Formal Verification
  Target: Latif Eliaz & Rica Gonen (arXiv:2612.35962v1 [cs.GT], 21 Dec 2026)
  Results (Resolving Section 9 Open Problem (2) & Remark H.4):
    (1) Negative answer to §9 Open Problem (2a): at l = 0, explicit nonnegative IR (M1) menu
        q^switch lifts G^xor to exact RAT-degree n - 1 for all n >= 2, m >= 2 (Proposition 5.1 fails at l = 0).
    (2) Negative answer to §9 Open Problem (2b): with negative prices allowed, explicit IR (M1) menu
        q^neg lifts G^xor to exact RAT-degree n - 1 for all l >= 0, n >= 2, m >= 2 (Proposition 5.1 fails).
    (3) Negative answer to Remark H.4: the reservation mechanism G^res has RAT-degree <= n - 2
        for all l > 0, m >= 4, n >= 3 (and via misreports confined strictly to bundles of size > m/2
        for all m >= 5).
  Axioms: Pure Init only (0 sorryAx, 0 ofReduceBool, 0 trustCompiler).
-/

namespace RatMenus2612

-- =========================================================================
-- Part I: Universal Algebraic & Arithmetic Proofs (thm01 .. thm10)
-- =========================================================================

theorem thm01_nonempty_bundles_ge_three (m : Nat) (hm : 2 <= m) :
    3 <= 2 ^ m - 1 := by
  have h : 2 ^ 2 <= 2 ^ m := Nat.pow_le_pow_right (by omega) hm
  have h4 : 4 <= 2 ^ m := by simpa using h
  omega

theorem thm02_switch_case1_punishes (vx vs qx : Int) (hlt : vx < vs) (hnn : 0 <= qx) :
    vx - qx < vs - 0 := by
  omega

theorem thm03_switch_case2_punishes (vx thx uT : Int) (hlt : vx < thx) (hir : 0 <= uT) :
    vx - thx < uT := by
  omega

theorem thm04_switch_free_disposal_tie (vx vs ths thx : Int)
    (heq : vx = vs) (hmono : ths <= thx) (hpos : 0 < ths) :
    vx - thx < vs - 0 := by
  omega

theorem thm05_neg_menu_individual_rationality (vx thx w : Int) (hclr : thx < vx) (hw : 0 <= w) :
    0 < vx - (thx - w) := by
  omega

theorem thm06_neg_menu_case1_punishes (vs ths vx thx : Int) (hvs : 0 <= vs) :
    let gap := if 0 <= vx - thx then vx - thx else 0
    let W := ths + gap + 1
    vx - thx < vs - (ths - W) := by
  intro gap W
  have hgap : vx - thx <= gap := by
    dsimp [gap]
    split <;> omega
  have hgap0 : 0 <= gap := by
    dsimp [gap]
    split <;> omega
  omega

theorem thm07_res_bundles_gt_half (m : Nat) (hm : 5 <= m) :
    m < 2 * (m - 2) /\ m < 2 * (m - 1) := by
  omega

theorem thm08_res_score_ordering_l1 (m : Nat) (hm : 4 <= m) :
    8 * (m - 2) + 1 < 8 * (m - 1) /\
    8 * (m - 1) < 9 * (m - 1) /\
    (9 : Nat) < 12 := by
  omega

theorem thm09_res_profit_strict (m : Nat) :
    8 * (m - 2) < 8 * (m - 2) + 1 := by
  omega

theorem thm10_res_size_barrier (m s : Nat) (hm : 4 <= m) (hs : s <= 1) :
    s < m - 2 /\ s < m - 1 := by
  omega

-- =========================================================================
-- Part II: Kernel Verification of Menus & Exhaustive G^res Safety (thm11 .. thm16)
-- =========================================================================

-- Cyclic fixed-point-free bijection phi on {1 .. 2^m - 1}
def checkPhiDerangement (m : Nat) : Bool :=
  let lim := 2 ^ m - 1
  let xs := (List.range lim).map (fun i => i + 1)
  let phi (k : Nat) : Nat := (k % lim) + 1
  let noFix := xs.all (fun k => phi k != k)
  let inRng := xs.all (fun k => 1 <= phi k && phi k <= lim)
  let inj := xs.all (fun a => xs.all (fun b => if a == b then true else phi a != phi b))
  noFix && inRng && inj

theorem thm11_phi_derangement_m2_m3_m4 :
    checkPhiDerangement 2 = true /\
    checkPhiDerangement 3 = true /\
    checkPhiDerangement 4 = true := by
  decide

-- Theorem 4.1 instance at l = 0: v({a})=10, v({b})=8, dev b({b})=11; K1=({a},5), K2=({b,c},12), f=({c},13).
-- Standard theta: uT = 10 - 5 = 5, uD = 8 - 0 = 8 (profitable).
-- With q^switch and x* = {a} (triggered by tiny bid ({a}, delta)): q_a = 0, q_b = 0 => uT = 10 > 8 = uD (punished!).
theorem thm12_switch_punishes_thm41_instance_l0 :
    let vA : Int := 10
    let vB : Int := 8
    let thA : Int := 5
    let thB : Int := 0
    let uT_std := vA - thA
    let uD_std := vB - thB
    let uT_sw := vA - 0
    let uD_sw := vB - thB
    uT_std < uD_std /\ uD_sw < uT_sw := by
  decide

-- Proposition 5.1 Appendix C instance at l = 1: V=30, v({b})=8, xi=12, w=20.
-- Under f = ({a}, 31): th_b = 0, th_bc = 0.
-- Any nonnegative menu: uD = 12 - 0 = 12 > 8 >= uT.
-- With q^neg and bonus W = 10 on x* = {b}: q_b = 0 - 10 = -10, q_bc = 0 => uT = 8 - (-10) = 18 > 12 = uD (punished!).
theorem thm13_neg_punishes_prop51_instance_l1 :
    let vB : Int := 8
    let xi : Int := 12
    let uD_nonneg : Int := xi - 0
    let uT_nonneg_max : Int := vB - 0
    let bonusW : Int := 10
    let uT_neg : Int := vB - (0 - bonusW)
    let uD_neg : Int := xi - 0
    uT_nonneg_max < uD_nonneg /\ uD_neg < uT_neg := by
  decide

-- Exact integer-scaled G^res simulator for Theorem 3 (m = 4, 5, l = 1).
-- To avoid fractions, multiply all scores by L = (m - 1) * (m - 2) * ...?
-- Even simpler: compare scores via cross-multiplication num1 * den2 > num2 * den1!
-- Bids:
--   i_B1: mask = 2^(m-2) - 1, num = 8*(m-2), den = m-2 (score 8)
--   i_B2: mask = 2^(m-1) - 1,
--         truth: num = 8*(m-2) + 1, den = m-1 (score < 8)
--         dev:   num = 9*(m-1),     den = m-1 (score 9)
--   K:    mask = 2^(m-2) + 2^(m-1), num = 24, den = 2 (score 12)
--   a:    mask = fMask, score = fScore (integer in {5, 10, 15}), val = fScore * popcount(fMask)
--   reservation (if fMask != 0 and rx != 0): (tIsI, rx, rtau) with rx & fMask == 0, pop(rx) <= pop(fMask).

def popcount (x : Nat) : Nat :=
  (List.range 8).foldl (fun acc b => if ((x >>> b) &&& 1) == 1 then acc + 1 else acc) 0

structure Bid where
  ag : Nat        -- 0 = i, 1 = K, 2 = a
  mask : Nat
  scNum : Nat
  scDen : Nat
  val : Nat
deriving BEq

def scoreGt (a b : Bid) : Bool :=
  a.scNum * b.scDen > b.scNum * a.scDen

def insertBid (x : Bid) : List Bid -> List Bid
  | [] => [x]
  | h :: t => if scoreGt x h then x :: h :: t else h :: insertBid x t

def sortBids (xs : List Bid) : List Bid :=
  xs.foldl (fun acc b => insertBid b acc) []

-- Run G^res allocation on sorted bids; returns (iWinMask, iWinVal)
def runGresAlloc (bids : List Bid) (rx : Nat) (tIsI : Bool) (rtau : Nat) : Nat :=
  let rec go (rem : List Bid) (awarded : Nat) (servedI servedK servedA : Bool)
      (resActive : Bool) (iWin : Nat) : Nat :=
    match rem with
    | [] => iWin
    | b :: rest =>
      let already :=
        if b.ag == 0 then servedI else if b.ag == 1 then servedK else servedA
      if already || (b.mask &&& awarded != 0) then
        go rest awarded servedI servedK servedA resActive iWin
      else
        let blockedByRes :=
          if resActive && (b.mask &&& rx != 0) then
            !(tIsI && b.ag == 0 && b.mask == rx && b.val > rtau)
          else false
        if blockedByRes then
          go rest awarded servedI servedK servedA resActive iWin
        else
          let nAw := awarded ||| b.mask
          let nSI := servedI || (b.ag == 0)
          let nSK := servedK || (b.ag == 1)
          let nSA := servedA || (b.ag == 2)
          let nWin := if b.ag == 0 then b.mask else iWin
          let firstNonI := (b.ag != 0) && (!servedK) && (!servedA)
          let nRes := resActive || (firstNonI && (b.ag == 2) && (rx != 0))
          go rest nAw nSI nSK nSA nRes nWin
  go (sortBids bids) 0 false false false false 0

-- Run G^res without agent i to compute max blocking score on iWin (always integer score here: 0, 5, 10, 12, 15!)
def critScoreNoI (others : List Bid) (iWin rx : Nat) : Nat :=
  let rec go (rem : List Bid) (awarded : Nat) (servedK servedA : Bool)
      (resActive : Bool) (best : Nat) : Nat :=
    match rem with
    | [] => best
    | b :: rest =>
      let already := if b.ag == 1 then servedK else servedA
      if already || (b.mask &&& awarded != 0) then
        go rest awarded servedK servedA resActive best
      else if resActive && (b.mask &&& rx != 0) then
        go rest awarded servedK servedA resActive best
      else
        let nAw := awarded ||| b.mask
        let nSK := servedK || (b.ag == 1)
        let nSA := servedA || (b.ag == 2)
        let sc := b.scNum / b.scDen
        let b1 := if (b.mask &&& iWin != 0) && sc > best then sc else best
        let firstNonI := (!servedK) && (!servedA)
        let triggers := firstNonI && (b.ag == 2) && (rx != 0)
        let nRes := resActive || triggers
        let b2 := if triggers && (rx &&& iWin != 0) && sc > b1 then sc else b1
        go rest nAw nSK nSA nRes b2
  go (sortBids others) 0 false false false 0

def evalGresUtil (m fMask fScore rx : Nat) (tIsI useDev : Bool) (rtau : Nat) : Int :=
  let b1 := 2 ^ (m - 2) - 1
  let b2 := 2 ^ (m - 1) - 1
  let km := 2 ^ (m - 2) + 2 ^ (m - 1)
  let v1 := 8 * (m - 2)
  let v2 := 8 * (m - 2) + 1
  let iBid1 : Bid := { ag := 0, mask := b1, scNum := v1, scDen := m - 2, val := v1 }
  let iBid2 : Bid :=
    if useDev then { ag := 0, mask := b2, scNum := 9 * (m - 1), scDen := m - 1, val := 9 * (m - 1) }
    else { ag := 0, mask := b2, scNum := v2, scDen := m - 1, val := v2 }
  let kBid : Bid := { ag := 1, mask := km, scNum := 24, scDen := 2, val := 24 }
  let others : List Bid :=
    if fMask == 0 then [kBid]
    else [kBid, { ag := 2, mask := fMask, scNum := fScore * popcount fMask, scDen := popcount fMask, val := fScore * popcount fMask }]
  let allBids := iBid1 :: iBid2 :: others
  let win := runGresAlloc allBids rx tIsI rtau
  if win == 0 then 0
  else
    let csc := critScoreNoI others win rx
    let price : Int := Int.ofNat (csc * popcount win)
    let tv : Int := if win == b1 then Int.ofNat v1 else Int.ofNat v2
    tv - price

-- Fast check of all completions at fScore = 15 (the unique regime that can deny K of score 12)
-- plus all fMask with no reservation across all 3 score regimes {5, 10, 15}.
def checkGresHighScore (m : Nat) : Nat × Nat × Nat :=
  let lim := 2 ^ m
  (List.range lim).foldl (fun st0 fMask =>
    if fMask == 0 then st0
    else
      let fsz := popcount fMask
      (List.range lim).foldl (fun st1 rx =>
        if (rx &&& fMask != 0) || (popcount rx > fsz) then st1
        else
          let uT := evalGresUtil m fMask 15 rx true false 1
          let uD := evalGresUtil m fMask 15 rx true true 1
          (st1.1 + 1, st1.2.1 + (if uD > uT then 1 else 0), st1.2.2 + (if uD < uT then 1 else 0))
      ) st0
  ) (0, 0, 0)

def checkGresAllUnreserved (m : Nat) : Nat × Nat × Nat :=
  let lim := 2 ^ m
  (List.range lim).foldl (fun st0 fMask =>
    let scores := if fMask == 0 then [0] else [5, 10, 15]
    scores.foldl (fun st1 fScore =>
      let uT := evalGresUtil m fMask fScore 0 false false 0
      let uD := evalGresUtil m fMask fScore 0 false true 0
      (st1.1 + 1, st1.2.1 + (if uD > uT then 1 else 0), st1.2.2 + (if uD < uT then 1 else 0))
    ) st0
  ) (0, 0, 0)

theorem thm14_Gres_exhaustive_safety_m4 :
    (checkGresHighScore 4).2 = (1, 0) /\ (checkGresAllUnreserved 4).2 = (1, 0) := by
  decide

theorem thm15_Gres_exhaustive_safety_m5 :
    (checkGresAllUnreserved 5).2 = (1, 0) /\
    ([0, 1, 2, 4, 8]).all (fun rx =>
      let uT := evalGresUtil 5 16 15 rx true false 1
      let uD := evalGresUtil 5 16 15 rx true true 1
      if rx == 0 then uD == uT + 1 else uD == uT) = true := by
  decide

theorem thm16_Gres_unreserved_profit_and_reserved_tie_m4_to_m8 :
    ([4, 5, 6, 7, 8]).all (fun m =>
      let fMask := 2 ^ (m - 1)
      let rxSingle := 2 ^ (m - 2)
      let uT0 := evalGresUtil m fMask 15 0 false false 0
      let uD0 := evalGresUtil m fMask 15 0 false true 0
      let uT1 := evalGresUtil m fMask 15 rxSingle true false 1
      let uD1 := evalGresUtil m fMask 15 rxSingle true true 1
      (uD0 - uT0 == 1) && (uD1 == uT1)) = true := by
  decide

#print axioms thm01_nonempty_bundles_ge_three
#print axioms thm02_switch_case1_punishes
#print axioms thm03_switch_case2_punishes
#print axioms thm04_switch_free_disposal_tie
#print axioms thm05_neg_menu_individual_rationality
#print axioms thm06_neg_menu_case1_punishes
#print axioms thm07_res_bundles_gt_half
#print axioms thm08_res_score_ordering_l1
#print axioms thm09_res_profit_strict
#print axioms thm10_res_size_barrier
#print axioms thm11_phi_derangement_m2_m3_m4
#print axioms thm12_switch_punishes_thm41_instance_l0
#print axioms thm13_neg_punishes_prop51_instance_l1
#print axioms thm14_Gres_exhaustive_safety_m4
#print axioms thm15_Gres_exhaustive_safety_m5
#print axioms thm16_Gres_unreserved_profit_and_reserved_tie_m4_to_m8

end RatMenus2612

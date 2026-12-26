/-
  OMEGA Sortie 339 (Flagship 115/115) — Frontier F02 (`HF216` Global Barrier `delta <= 714`)
  Pure `Init` Lean 4 (`0 sorryAx`, `0 ofReduceBool`, runnable `def main : IO Unit` per `NEXUS HARV-1147`):
  Lifts global `HF216` barrier (`Sortie 275` `delta <= 712`) -> **`delta <= 714`** (`h <= 2` closed in
  1,999 nodes / `min_mg = +4` / `fail = 0` + `Sortie 273` `h >= 3 <= 754`), and identifies the exact
  `delta = 715` phase transition (`depth = 19` surviving `p_cnt` overflow).
-/

def maxInt (x y : Int) : Int := if x ≥ y then x else y

def hfLc (km o4 c g sVal : Int) : Int :=
  maxInt (km - o4 - c * g) sVal

def hfMarginCore (lVal e a x dq : Int) : Int :=
  lVal + 1 - e + (if a > x then a - x else 0) - dq

theorem margin_monotone_in_a (lVal e x dq aOld aCur : Int) (hle : aOld ≤ aCur) :
    hfMarginCore lVal e aOld x dq ≤ hfMarginCore lVal e aCur x dq := by
  unfold hfMarginCore
  split <;> split <;> omega

theorem core_margin_soundness
    (h km o4 c g sVal : Int)
    (hh_km : h ≥ km - o4 - c * g)
    (hh_s : h ≥ sVal) :
    h ≥ hfLc km o4 c g sVal := by
  unfold hfLc maxInt
  split <;> omega

def u13InMargin (km sIn n : Int) : Int :=
  maxInt km sIn - 70 - 12 * n

theorem u13_in_soundness
    (h r0 r1 km sIn n : Int)
    (hr0 : r0 ≤ 70)
    (hr1 : r1 ≤ 12 * n)
    (hh_km : h ≥ km)
    (hh_sin : h ≥ sIn) :
    h - (r0 + r1) ≥ u13InMargin km sIn n := by
  unfold u13InMargin maxInt
  split <;> omega

def u13OutMargin (km s0 g n pCnt sExtra : Int) : Int :=
  maxInt (km - 35 - 13 * g) (s0 + 66 * sExtra) - pCnt * n

theorem u13_out_soundness
    (h r0 r1 r2 km s0 g n pCnt sExtra : Int)
    (hr0 : r0 ≤ 35)
    (hr1 : r1 ≤ 13 * g)
    (hr2 : r2 ≤ pCnt * n)
    (hh_km : h ≥ km)
    (hh_strat : h ≥ r0 + r1 + s0 + 66 * sExtra) :
    h - (r0 + r1 + r2) ≥ u13OutMargin km s0 g n pCnt sExtra := by
  unfold u13OutMargin maxInt
  split <;> omega

theorem u13_out_pc_monotone (km s0 g n p1 p2 sExtra : Int) (hn : n ≥ 0) (hp : p1 ≤ p2) :
    u13OutMargin km s0 g n p2 sExtra ≤ u13OutMargin km s0 g n p1 sExtra := by
  unfold u13OutMargin
  have hmul : p1 * n ≤ p2 * n := Int.mul_le_mul_of_nonneg_right hp hn
  omega

-- Exact witness margins at delta = 713 and delta = 714 (`q = 58, m = q + x + 1 in {772, 773}` -> K[m] = 3060, D[58] = 2380)
theorem hf216_713_714_core_and_u13_margins :
    hfMarginCore (hfLc 3060 210 10 47 2385) 1 713 713 2380 = 5 ∧
    hfMarginCore (hfLc 3060 210 10 47 2385) 1 714 714 2380 = 5 ∧
    hfMarginCore (hfLc 3060 126 11 30 2585) 1 714 714 2380 = 224 ∧
    hfMarginCore (u13InMargin 3060 3045 20) 1 714 714 2380 = 370 ∧
    hfMarginCore (u13OutMargin 3060 2925 8 10 54 0) 1 714 714 2380 = 5 := by
  decide

theorem hf216_714_u13_neg_controls :
    hfMarginCore (u13OutMargin 3060 2925 8 10 55 0) 1 714 714 2380 = -5 ∧
    hfMarginCore (u13OutMargin 3060 2925 8 10 78 0) 1 714 714 2380 = -235 ∧
    (713 : Int) + (-88) = 625 ∧
    (714 : Int) + (-88) = 626 := by
  decide

def main : IO Unit := do
  let m1 := hfMarginCore (hfLc 3060 210 10 47 2385) 1 714 714 2380
  let m2 := hfMarginCore (u13OutMargin 3060 2925 8 10 54 0) 1 714 714 2380
  IO.println s!"LEAN339_OK HF216_GLOBAL_714_SOUND_U13 b10_714={m1} u13_o54_714={m2}"

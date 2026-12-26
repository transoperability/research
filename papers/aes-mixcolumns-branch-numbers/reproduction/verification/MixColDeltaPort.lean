-- Init-only Lean 4 port of raw/classwise.py (finite exclusion test Delta_{s,n}(c),
-- Wang-Zhao-Liu-Sun arXiv:2612.03031 Sec. VII + App. A for the recurrence). 0 Mathlib, 0 sorry.
-- Purpose: execute the SAME finite DP in a second language/runtime and compare with classwise.py.
-- Honest scope: this checks the Python->Lean transcription of the DP, NOT the paper reading, and
-- "Delta(c) > 0  =>  no XOR circuit of length c" is the paper's theorem, not proved here.
namespace MixColDeltaPort

def INF : Int := 1000000000
def iadd (a b : Int) : Int := if a ≥ INF ∨ b ≥ INF then INF else a + b
def imin (a b : Int) : Int := if a ≤ b then a else b
def rng (lo hi : Int) : List Int :=
  if hi < lo then [] else (List.range (Int.toNat (hi - lo) + 1)).map fun i => lo + Int.ofNat i
def pos (x : Int) : Int := if x > 0 then x else 0
def g4 (s l : Int) : Int := if l == 0 then 0 else if l % 2 == 1 then 2 * s else 2 * (s - 1)
def gainF (s l : Int) : Int :=
  max (max 0 (4 * (s + 1) * (l - 1) - 4 * (l * l / 4) - 2 * s * l)) (g4 s l)
def gainP (s a rho eps : Int) : Int :=
  if a == 0 then (s + 3) * rho else
  let tau := 8 * a - 4 * s + 4 + (3 * s + 1) * rho
  if eps == 0 then
    (if rho == 0 then max (max 0 (2 * a * (s + 1 - a))) (g4 s a) + pos tau else pos (tau + g4 s a))
  else
    let gm := if a ≤ 2 then g4 s a else 0
    if rho == 0 then gm + pos tau else pos (tau + gm)

abbrev Tab := Array (Array (Array Int))

def mkUF (s : Int) (Nmax Mmax Bmax : Nat) : Tab := Id.run do
  let mut T : Tab := #[(Array.range (Nmax + 1)).map fun N =>
    (Array.range (Bmax + 1)).map fun _ => if N == 0 then (0 : Int) else INF]
  for M in [1:Mmax + 1] do
    let prev := T[M - 1]!
    let row := (Array.range (Nmax + 1)).map fun (N : Nat) => (Array.range (Bmax + 1)).map fun (b : Nat) =>
      if (N : Int) < (s + 1) * (M : Int) then INF else
      (rng (s + 1) ((N : Int) - (s + 1) * ((M : Int) - 1))).foldl
        (fun best l => [0, 1].foldl (fun best (eps : Nat) =>
          if eps > b then best else
          imin best (iadd ((1 - (eps : Int)) * gainF s l) (prev[N - l.toNat]![b - eps]!))) best) INF
    T := T.push row
  return T

def mkUP (s : Int) (Nmax Rmax Bmax : Nat) : Tab := Id.run do
  let mut T : Tab := #[(Array.range (Rmax + 1)).map fun (R : Nat) =>
    (Array.range (Bmax + 1)).map fun _ => (s + 3) * (Int.ofNat R)]
  for N in [1:Nmax + 1] do
    let row := (Array.range (Rmax + 1)).map fun (R : Nat) => (Array.range (Bmax + 1)).map fun (b : Nat) =>
      (rng 1 (N : Int)).foldl (fun best a =>
        (List.range (R + 1)).foldl (fun best (rho : Nat) =>
          [0, 1].foldl (fun best (eps : Nat) =>
            if eps > b then best else
            if eps == 1 ∧ a + (rho : Int) < 2 then best else
            imin best (iadd (gainP s a (rho : Int) (eps : Int)) (T[N - a.toNat]![R - rho]![b - eps]!))) best) best) INF
    T := T.push row
  return T

def delta (s n c : Int) : Int := Id.run do
  let dlo := max 0 (c - 2 * n)
  let dhi := min (min (c - n) (c - 2 * n + (2 * n) / (s + 1))) (((s + 1) * c - (2 * s + 1) * n) / s)
  let Bmax := (max dhi 0).toNat
  let Nmax := (2 * n).toNat
  let Mmax := ((2 * n) / (s + 1)).toNat + 1
  let UF := mkUF s Nmax Mmax Bmax
  let UP := mkUP s Nmax Bmax Bmax
  let mut best : Int := INF
  for d in rng dlo dhi do
    let m := 2 * n - c + d
    if m < 0 then continue
    for dI in rng 0 d do
      for dII in rng 0 (d - dI) do
        for dC in rng 0 (d - dI - dII) do
          let dIII := d - dI - dII - dC
          for t in rng 0 (c - n) do
            let E := n + t - dIII - dII
            if E - dC < 0 ∨ E < 0 then continue
            let lo0 := (s + 1) * m
            let hi0 := min (2 * n - E) (c - n - t + m)
            let (lo, hi) := if m == 0 then (0, min 0 hi0) else (lo0, hi0)
            for nF in rng lo hi do
              if m == 0 ∧ nF != 0 then continue
              let NP0 := 2 * n - nF - E
              if NP0 < 0 then continue
              -- G(...) = 4*dII + min_b ( UF(nF,m,b) + UP(NP0,dC,dI-b) )
              let mut gg : Int := INF
              for b in rng 0 dI do
                let uf := if m.toNat > Mmax then INF else UF[m.toNat]![nF.toNat]![b.toNat]!
                let up := UP[NP0.toNat]![dC.toNat]![(dI - b).toNat]!
                gg := imin gg (iadd uf up)
              if gg ≥ INF then continue
              let g := 4 * dII + gg
              let v := 2 * (s + 2) * t + 8 * nF + g - 2 * (8 - s) * n - (4 * s + 6) * dIII
                        - (6 * s + 4) * dII - (7 * s - 3) * dC
              if v < best then best := v
  return best

#eval (List.range 12).map fun i => (((56 + i : Nat) : Int), delta 5 32 ((56 + i : Nat) : Int))

-- paper Table II calibration points (s, n=s*k, c_max, Delta(c_max)) and Delta(c_max+1)
#eval [(5,20,40),(6,24,50),(7,28,59),(8,32,68)].map
  fun (p : Int × Int × Int) => (p.1, p.2.1, p.2.2, delta p.1 p.2.1 p.2.2, delta p.1 p.2.1 (p.2.2 + 1))

/-- Delta_{5,32}(c) > 0 (INF counts: empty finite structure) for EVERY c <= 64; Delta(65) = 0. -/
theorem delta_s5_n32_positive_below_65 :
    (List.range 65).all (fun c => decide (delta 5 32 (Int.ofNat c) > 0)) = true := by native_decide
theorem delta_s5_n32_at_65 : delta 5 32 65 = 0 := by native_decide
theorem delta_61_to_64 : [delta 5 32 61, delta 5 32 62, delta 5 32 63, delta 5 32 64] = [100, 72, 48, 24] := by
  native_decide

/-- Bridge stated as an explicit hypothesis (the paper's theorem, NOT proved here). -/
theorem lb65_from_bridge (Realizable : Int → Prop)
    (bridge : ∀ c : Int, delta 5 32 c > 0 → ¬ Realizable c) (c : Nat)
    (h : Realizable (Int.ofNat c)) : c ≥ 65 := by
  by_cases hc : c ≥ 65
  · exact hc
  · exfalso
    have hlt : c < 65 := Nat.lt_of_not_le hc
    have hall := delta_s5_n32_positive_below_65
    rw [List.all_eq_true] at hall
    have := hall c (List.mem_range.mpr hlt)
    exact bridge _ (of_decide_eq_true this) h

#print axioms delta_s5_n32_positive_below_65
#print axioms lb65_from_bridge

end MixColDeltaPort

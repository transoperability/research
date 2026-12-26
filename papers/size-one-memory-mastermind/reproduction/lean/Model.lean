import Std

namespace Mastermind

structure Board where
  pegs : Nat
  colours : Nat
  blackWhite : Bool
  budget : Nat
  first : Nat
  moves : Array (Nat × Nat × Nat)
  deriving Repr

def digits (pegs colours id : Nat) : List Nat :=
  (List.range pegs).map fun i => id / colours ^ (pegs - i - 1) % colours

def reply (p c : Nat) (blackWhite : Bool) (q s : Nat) : Nat :=
  let xs := digits p c q
  let ys := digits p c s
  let black := ((xs.zip ys).filter (fun (a,b) => a == b)).length
  if blackWhite then
    let common :=  ((List.range c).map fun colour =>
      min (xs.count colour) (ys.count colour)).sum
    black * (p+1) + (common-black)
  else black


-- Hand-computed checks of `reply` (colours numbered from 0, codes read in base c).
-- 0112 against 0001 (1223 against 1112 in 1-based colours): one black, one white.
example : reply 4 6 true 44 1 = 1 * 5 + 1 := by decide
-- 0011 against 0101 (repeated colours): two black, two white.
example : reply 4 6 true 7 37 = 2 * 5 + 2 := by decide
-- black-peg: 0012 against 0021 with three colours: two black.
example : reply 4 3 false 5 7 = 2 := by decide

def memoryKey (p q a : Nat) : Nat := q * (p+1)^2 + a

def policy (b : Board) : Std.HashMap Nat Nat :=
  b.moves.foldl (fun table (q,a,next) => table.insert (memoryKey b.pegs q a) next) {}

def wins (b : Board) (table : Std.HashMap Nat Nat) (secret : Nat) :
    Nat → Nat → Bool
  | 0, _ => false
  | fuel+1, q =>
    if q >= b.colours ^ b.pegs then false else
    if q == secret then true else
    match table[memoryKey b.pegs q (reply b.pegs b.colours b.blackWhite q secret)]? with
    | none => false
    | some next => wins b table secret fuel next

def boardChecks (b : Board) : Bool :=
  let table := policy b
  table.size == b.moves.size &&
  (List.range (b.colours ^ b.pegs)).all (fun s => wins b table s b.budget b.first)

theorem replay_is_total_on_board {b : Board} (h : boardChecks b = true)
    (secret : Nat) (legal : secret < b.colours ^ b.pegs) :
    wins b (policy b) secret b.budget b.first = true := by
  simp only [boardChecks, Bool.and_eq_true] at h
  exact List.all_eq_true.mp h.2 secret (List.mem_range.mpr legal)

end Mastermind

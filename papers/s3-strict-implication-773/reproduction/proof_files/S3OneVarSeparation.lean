-- Pure Init Lean 4.35.0 kernel proof for Round 33 (METAPHYSICA_S3_ONEVAR_COUNT)
set_option maxRecDepth 8192
set_option maxHeartbeats 0

namespace S3OneVar

inductive Term where
  | g : Term
  | imp : Term → Term → Term

def atList (xs : List Nat) (i : Nat) : Nat :=
  match xs, i with
  | x :: _, 0 => x
  | _ :: xs, k + 1 => atList xs k
  | [], _ => 0

def atMat (m : List (List Nat)) (i j : Nat) : Nat :=
  match m, i with
  | row :: _, 0 => atList row j
  | _ :: rows, k + 1 => atMat rows k j
  | [], _ => 0

def evalTerm (tbl : List (List Nat)) : Term → Nat
  | Term.g => 1
  | Term.imp a b => atMat tbl (evalTerm tbl a) (evalTerm tbl b)

def isSquareValid (n : Nat) (tbl : List (List Nat)) : Bool :=
  tbl.length == n &&
  tbl.all (fun row => row.length == n && row.all (fun v => decide (v < n)))

def leBool (tbl : List (List Nat)) (a b : Nat) : Bool :=
  atMat tbl a b == 0

def checkP1ToP6 (n : Nat) (tbl : List (List Nat)) : Bool :=
  let rng := List.range n
  decide (n >= 2) &&
  isSquareValid n tbl &&
  rng.all (fun a => leBool tbl a a && leBool tbl (atMat tbl 0 a) a) &&
  rng.all (fun a => rng.all (fun b =>
    let ab := atMat tbl a b
    (a == b || !(leBool tbl a b && leBool tbl b a)) &&
    leBool tbl ab 0 &&
    leBool tbl (atMat tbl a ab) ab &&
    rng.all (fun c =>
      (!(leBool tbl a b && leBool tbl b c) || leBool tbl a c) &&
      leBool tbl ab (atMat tbl (atMat tbl c a) (atMat tbl c b)) &&
      leBool tbl ab (atMat tbl (atMat tbl b c) (atMat tbl a c)))))

def closureStep (tbl : List (List Nat)) (s : List Nat) : List Nat :=
  let news := s.flatMap (fun a => s.flatMap (fun b => [atMat tbl a b, atMat tbl b a]))
  news.foldl (fun acc v => if acc.contains v then acc else acc ++ [v]) s

def reachFromGen (fuel : Nat) (tbl : List (List Nat)) (s : List Nat) : List Nat :=
  match fuel with
  | 0 => s
  | f + 1 =>
      let nxt := closureStep tbl s
      if nxt.length == s.length then s else reachFromGen f tbl nxt

def isOneGen (n : Nat) (tbl : List (List Nat)) : Bool :=
  (reachFromGen n tbl [1]).length == n

def mergePair (par : List Nat) (a b : Nat) : List Nat :=
  let ra := atList par a
  let rb := atList par b
  if ra == rb then par
  else
    let lo := if ra < rb then ra else rb
    let hi := if ra < rb then rb else ra
    List.map (fun p => if p == hi then lo else p) par

-- Faster BFS-like congruence propagation: expand pairs from active partition!
def congStep (n : Nat) (tbl : List (List Nat)) (par : List Nat) : List Nat :=
  let rng := List.range n
  rng.foldl (fun acc x =>
    rng.foldl (fun acc2 y =>
      if decide (x < y) && atList acc2 x == atList acc2 y then
        rng.foldl (fun acc3 z =>
          let a1 := mergePair acc3 (atMat tbl x z) (atMat tbl y z)
          mergePair a1 (atMat tbl z x) (atMat tbl z y)) acc2
      else acc2) acc) par

def cgClosure (fuel n : Nat) (tbl : List (List Nat)) (par : List Nat) : List Nat :=
  match fuel with
  | 0 => par
  | f + 1 =>
      let nxt := congStep n tbl par
      if nxt == par then par else cgClosure f n tbl nxt

-- Check that for EVERY pair u < v, Cg(u, v) identifies monolith pair (m0, m1)
def monolithCheck (n : Nat) (tbl : List (List Nat)) (m0 m1 : Nat) : Bool :=
  let rng := List.range n
  m0 != m1 && decide (m0 < n) && decide (m1 < n) &&
  rng.all (fun u => rng.all (fun v =>
    if decide (u < v) then
      let par0 := mergePair (List.range n) u v
      let fin := cgClosure n n tbl par0
      atList fin m0 == atList fin m1
    else true))

def ksS4Remapped : List (List Nat) := [[0, 2, 2, 3, 4, 5, 6, 7, 8], [0, 0, 3, 3, 5, 5, 6, 7, 8], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 4, 4, 0, 4, 0, 0, 0, 0], [0, 6, 6, 6, 0, 0, 6, 0, 0], [0, 2, 2, 6, 4, 0, 6, 0, 0], [0, 4, 4, 7, 4, 7, 0, 7, 0], [0, 2, 2, 6, 4, 8, 6, 0, 8], [0, 2, 2, 3, 4, 7, 6, 7, 0]]

def siLe8Tables : List (List (List Nat)) := [
  [[0, 1], [0, 0]], [[0, 2, 2], [2, 0, 2], [0, 0, 0]], [[0, 2, 2], [0, 0, 2], [0, 0, 0]], [[0, 3, 2, 3], [2, 0, 2, 2], [0, 3, 0, 3], [0, 0, 0, 0]], [[0, 3, 2, 3], [2, 0, 2, 3], [0, 3, 0, 3], [0, 0, 0, 0]], [[0, 3, 2, 3], [0, 0, 2, 2], [0, 3, 0, 3], [0, 0, 0, 0]], [[0, 2, 2, 3], [3, 0, 3, 3], [0, 0, 0, 3], [0, 0, 0, 0]], [[0, 4, 2, 3, 4], [2, 0, 2, 3, 3], [0, 4, 0, 3, 4], [0, 4, 0, 0, 4], [0, 0, 0, 0, 0]], [[0, 5, 2, 3, 4, 5], [0, 0, 2, 2, 4, 4], [0, 5, 0, 3, 4, 5], [0, 4, 0, 0, 4, 4], [0, 3, 0, 3, 0, 3], [0, 0, 0, 0, 0, 0]], [[0, 5, 2, 3, 4, 5], [2, 0, 2, 2, 4, 4], [0, 5, 0, 3, 4, 5], [0, 4, 0, 0, 4, 4], [0, 3, 0, 3, 0, 3], [0, 0, 0, 0, 0, 0]], [[0, 6, 2, 3, 4, 5, 6], [2, 0, 2, 3, 3, 5, 5], [0, 6, 0, 3, 4, 5, 6], [0, 6, 0, 0, 4, 5, 6], [0, 5, 0, 0, 0, 5, 5], [0, 4, 0, 0, 4, 0, 4], [0, 0, 0, 0, 0, 0, 0]], [[0, 7, 2, 3, 4, 5, 6, 7], [2, 0, 2, 3, 3, 5, 6, 6], [0, 7, 0, 3, 4, 5, 6, 7], [0, 7, 0, 0, 4, 5, 5, 7], [0, 5, 0, 0, 0, 5, 5, 5], [0, 4, 0, 3, 4, 0, 3, 4], [0, 4, 0, 0, 4, 0, 0, 4], [0, 0, 0, 0, 0, 0, 0, 0]]
]

def cand10Table : List (List Nat) := [[0, 2, 2, 3, 4, 5, 6, 7, 8, 9], [3, 0, 4, 3, 4, 7, 6, 7, 8, 9], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 2, 2, 0, 4, 5, 6, 7, 8, 9], [0, 5, 5, 0, 0, 5, 0, 0, 0, 0], [0, 6, 6, 0, 6, 0, 6, 0, 0, 0], [0, 5, 5, 0, 8, 5, 0, 8, 8, 0], [0, 2, 2, 0, 6, 5, 6, 0, 0, 0], [0, 2, 2, 0, 6, 5, 6, 9, 0, 9], [0, 2, 2, 0, 4, 5, 6, 8, 8, 0]]

def termLhs : Term := (Term.imp (Term.imp (Term.imp (Term.imp (Term.imp (Term.imp Term.g (Term.imp (Term.imp Term.g Term.g) Term.g)) Term.g) Term.g) (Term.imp Term.g (Term.imp (Term.imp Term.g Term.g) Term.g))) (Term.imp Term.g (Term.imp (Term.imp Term.g (Term.imp (Term.imp Term.g Term.g) Term.g)) Term.g))) (Term.imp Term.g (Term.imp Term.g Term.g)))
def termRhs : Term := (Term.imp (Term.imp (Term.imp (Term.imp (Term.imp (Term.imp Term.g (Term.imp (Term.imp Term.g Term.g) Term.g)) Term.g) Term.g) (Term.imp Term.g (Term.imp (Term.imp Term.g Term.g) Term.g))) (Term.imp Term.g (Term.imp Term.g Term.g))) (Term.imp Term.g (Term.imp Term.g Term.g)))

theorem ks_s4_9x9_valid :
    checkP1ToP6 9 ksS4Remapped = true &&
    isOneGen 9 ksS4Remapped = true &&
    (List.range 9).all (fun a => atMat ksS4Remapped a 0 == 0) = true := by
  decide +kernel

theorem si_le8_12_all_valid :
    siLe8Tables.length == 12 &&
    siLe8Tables.all (fun tbl =>
      let n := tbl.length
      checkP1ToP6 n tbl && isOneGen n tbl &&
      monolithCheck n tbl 0 (if n == 2 then 1 else 2)) = true := by
  decide +kernel

theorem cand10_valid_si_and_not_s4 :
    checkP1ToP6 10 cand10Table = true &&
    isOneGen 10 cand10Table = true &&
    monolithCheck 10 cand10Table 0 3 = true &&
    atMat cand10Table 1 0 == 3 := by
  decide +kernel

theorem le8_terms_collapse :
    siLe8Tables.all (fun tbl => evalTerm tbl termLhs == evalTerm tbl termRhs) = true := by
  decide +kernel

theorem cand10_terms_separate :
    evalTerm cand10Table termLhs == 0 &&
    evalTerm cand10Table termRhs == 3 := by
  decide +kernel

end S3OneVar

#print axioms S3OneVar.ks_s4_9x9_valid
#print axioms S3OneVar.si_le8_12_all_valid
#print axioms S3OneVar.cand10_valid_si_and_not_s4
#print axioms S3OneVar.le8_terms_collapse
#print axioms S3OneVar.cand10_terms_separate

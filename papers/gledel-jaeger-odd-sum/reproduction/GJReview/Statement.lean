import Init

namespace GJReview

abbrev Word := Nat × Nat × Nat

def Legal (a b c : Nat) (x : Word) : Prop :=
  x.1 < a ∧ x.2.1 < b ∧ x.2.2 < c

def score (q x : Word) : Nat :=
  (if q.1 = x.1 then 1 else 0) +
  (if q.2.1 = x.2.1 then 1 else 0) +
  (if q.2.2 = x.2.2 then 1 else 0)

def answers (qs : List Word) (x : Word) : List Nat :=
  qs.map (fun q => score q x)

def Resolves (a b c : Nat) (qs : List Word) : Prop :=
  (∀ q ∈ qs, Legal a b c q) ∧
    ∀ x y, Legal a b c x → Legal a b c y → answers qs x = answers qs y → x = y

def HasResolvingList (a b c k : Nat) : Prop :=
  ∃ qs, qs.length ≤ k ∧ Resolves a b c qs

def EightUpperBounds : Prop :=
  HasResolvingList 6 6 10 11 ∧ HasResolvingList 6 7 9 11 ∧
  HasResolvingList 6 8 8 11 ∧ HasResolvingList 7 7 8 11 ∧
  HasResolvingList 6 7 10 11 ∧ HasResolvingList 6 8 9 11 ∧
  HasResolvingList 7 7 9 11 ∧ HasResolvingList 7 8 8 11

end GJReview

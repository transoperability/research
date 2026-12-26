import Lean

namespace WeightedAggregation

def weighted : List (Int × Int) → Int
  | [] => 0
  | (w, x) :: rest => w * x + weighted rest

def scaleValues (h : Int) : List (Int × Int) → List (Int × Int)
  | [] => []
  | (w, x) :: rest => (w, h * x) :: scaleValues h rest

theorem scale_commutes (h : Int) (rows : List (Int × Int)) :
    weighted (scaleValues h rows) = h * weighted rows := by
  induction rows with
  | nil => simp [weighted, scaleValues]
  | cons row rest ih =>
    obtain ⟨w, x⟩ := row
    simp only [weighted, scaleValues, ih, Int.mul_add]
    ac_rfl

theorem append (left right : List (Int × Int)) :
    weighted (left ++ right) = weighted left + weighted right := by
  induction left with
  | nil => simp [weighted]
  | cons row rest ih =>
    obtain ⟨w, x⟩ := row
    simp [weighted, ih, Int.add_assoc]

#print axioms scale_commutes
#print axioms append

end WeightedAggregation

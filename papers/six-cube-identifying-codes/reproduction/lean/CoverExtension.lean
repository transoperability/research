-- Exact edge-separation counts for the nested optimal cover and code.
namespace CoverExtension

def cover : List Nat := [0, 3, 14, 17, 28, 31, 37, 41, 45, 50, 54, 58]

def closedBall (v : Nat) : List Nat :=
  v :: (List.range 6).map (fun j => v ^^^ (1 <<< j))

def record (code : List Nat) (v : Nat) : List Nat :=
  (closedBall v).filter (fun w => code.contains w)

def sameSet (a b : List Nat) : Bool :=
  a.all (fun x => b.contains x) && b.all (fun x => a.contains x)

def edges : List (Nat × Nat) :=
  (List.range 64).flatMap fun u =>
    ((List.range 6).map (fun j => u ^^^ (1 <<< j))).filterMap fun v =>
      if u < v then some (u, v) else none

def unseparated (code : List Nat) : Nat :=
  (edges.filter (fun (u, v) => sameSet (record code u) (record code v))).length

theorem cover_size : cover.length = 12 := by decide
theorem cover_nodup : cover.Nodup := by decide
theorem cover_dominates : (List.range 64).all (fun v => !(record cover v).isEmpty) = true :=
  by decide
set_option maxRecDepth 2048 in
theorem edge_count : edges.length = 192 := by decide
theorem extension_counts :
    (unseparated cover, unseparated (1 :: cover), unseparated (30 :: cover),
      unseparated (1 :: 30 :: cover)) = (18, 9, 9, 0) := by decide
theorem extension_nodup : (1 :: 30 :: cover).Nodup := by decide

#print axioms cover_dominates
#print axioms extension_counts
end CoverExtension

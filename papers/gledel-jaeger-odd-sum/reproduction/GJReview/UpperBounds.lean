import GJReview.Statement

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

namespace GJReview

private def words (a b c : Nat) : List Word :=
  (List.range a).flatMap fun x =>
    (List.range b).flatMap fun y => (List.range c).map fun z => (x,y,z)

private theorem mem_words (x : Word) (h : Legal a b c x) : x ∈ words a b c := by
  rcases x with ⟨i,j,k⟩
  exact List.mem_flatMap.mpr ⟨i, List.mem_range.mpr h.1,
    List.mem_flatMap.mpr ⟨j, List.mem_range.mpr h.2.1,
      List.mem_map.mpr ⟨k, List.mem_range.mpr h.2.2, rfl⟩⟩⟩

private def pack (qs : List Word) (x : Word) : Nat :=
  qs.foldl (fun n q => n * 4 + score q x) 0

private theorem pack_of_answers_eq {qs : List Word} {x y : Word}
    (h : answers qs x = answers qs y) : pack qs x = pack qs y := by
  have lift (s : Word) :
      (answers qs s).foldl (fun n d => n * 4 + d) 0 = pack qs s := by
    simp [answers, pack, List.foldl_map]
  rw [← lift x, ← lift y, h]

private def nodupB : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && nodupB xs

private theorem nodup_of_nodupB {xs : List Nat} (h : nodupB xs = true) : xs.Nodup := by
  induction xs with
  | nil => exact List.nodup_nil
  | cons a xs ih =>
    simp only [nodupB, Bool.and_eq_true, Bool.not_eq_true'] at h
    exact List.nodup_cons.mpr ⟨fun hm => (by simp [hm] at h : False), ih h.2⟩

private theorem eq_of_nodup_map {α : Type} {f : α → Nat} {xs : List α}
    (h : (xs.map f).Nodup) {x y : α} (hx : x ∈ xs) (hy : y ∈ xs)
    (he : f x = f y) : x = y := by
  induction xs with
  | nil => simp at hx
  | cons a xs ih =>
    have ⟨ha, ht⟩ := List.nodup_cons.mp h
    rcases List.mem_cons.mp hx with hxa | hxt <;>
      rcases List.mem_cons.mp hy with hya | hyt
    · exact hxa.trans hya.symm
    · have hm : f y ∈ xs.map f := List.mem_map.mpr ⟨y, hyt, rfl⟩
      have hf : f a = f y := (congrArg f hxa.symm).trans he
      exact (ha (hf.symm ▸ hm)).elim
    · have hm : f x ∈ xs.map f := List.mem_map.mpr ⟨x, hxt, rfl⟩
      have hf : f x = f a := he.trans (congrArg f hya)
      exact (ha (hf ▸ hm)).elim
    · exact ih ht hxt hyt

private theorem resolves_of_check (qs : List Word)
    (legal : ∀ q ∈ qs, Legal a b c q)
    (distinct : nodupB ((words a b c).map (pack qs)) = true) : Resolves a b c qs :=
  ⟨legal, fun x y hx hy ha =>
    eq_of_nodup_map (nodup_of_nodupB distinct) (mem_words x hx) (mem_words y hy)
      (pack_of_answers_eq ha)⟩


def q_6_6_10 : List Word := [(0, 0, 0), (0, 1, 0), (0, 1, 1), (1, 0, 1), (0, 2, 2), (2, 3, 3), (3, 4, 4), (4, 3, 5), (2, 4, 6), (3, 5, 7), (4, 5, 8)]
theorem upper_6_6_10 : HasResolvingList 6 6 10 11 := by
  refine ⟨q_6_6_10, by decide, resolves_of_check _ ?_ (by decide)⟩
  simp [q_6_6_10, Legal]

def q_6_7_9 : List Word := [(0, 0, 0), (1, 1, 1), (2, 2, 2), (1, 3, 3), (3, 3, 2), (4, 4, 4), (4, 4, 5), (4, 1, 6), (2, 5, 1), (5, 3, 0), (2, 0, 7)]
theorem upper_6_7_9 : HasResolvingList 6 7 9 11 := by
  refine ⟨q_6_7_9, by decide, resolves_of_check _ ?_ (by decide)⟩
  simp [q_6_7_9, Legal]

def q_6_8_8 : List Word := [(0, 0, 0), (1, 0, 0), (1, 0, 1), (2, 0, 2), (1, 1, 3), (3, 2, 4), (3, 3, 3), (4, 4, 4), (2, 5, 5), (4, 6, 6), (4, 6, 7)]
theorem upper_6_8_8 : HasResolvingList 6 8 8 11 := by
  refine ⟨q_6_8_8, by decide, resolves_of_check _ ?_ (by decide)⟩
  simp [q_6_8_8, Legal]

def q_7_7_8 : List Word := [(0, 0, 0), (1, 1, 1), (1, 2, 2), (2, 3, 3), (3, 4, 4), (4, 2, 5), (5, 3, 0), (2, 5, 4), (0, 6, 2), (2, 1, 6), (1, 5, 7)]
theorem upper_7_7_8 : HasResolvingList 7 7 8 11 := by
  refine ⟨q_7_7_8, by decide, resolves_of_check _ ?_ (by decide)⟩
  simp [q_7_7_8, Legal]

def q_6_7_10 : List Word := [(0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 2, 2), (2, 3, 0), (1, 4, 3), (3, 2, 4), (4, 4, 5), (3, 5, 6), (5, 3, 7), (4, 5, 8)]
theorem upper_6_7_10 : HasResolvingList 6 7 10 11 := by
  refine ⟨q_6_7_10, by decide, resolves_of_check _ ?_ (by decide)⟩
  simp [q_6_7_10, Legal]

def q_6_8_9 : List Word := [(0, 0, 0), (0, 0, 1), (1, 0, 1), (2, 1, 2), (3, 2, 2), (4, 3, 3), (5, 4, 4), (2, 5, 5), (5, 3, 6), (4, 4, 7), (3, 6, 5)]
theorem upper_6_8_9 : HasResolvingList 6 8 9 11 := by
  refine ⟨q_6_8_9, by decide, resolves_of_check _ ?_ (by decide)⟩
  simp [q_6_8_9, Legal]

def q_7_7_9 : List Word := [(0, 0, 0), (1, 1, 1), (2, 2, 2), (2, 3, 2), (2, 4, 1), (1, 4, 3), (0, 5, 4), (3, 6, 5), (4, 6, 5), (5, 0, 6), (5, 5, 7)]
theorem upper_7_7_9 : HasResolvingList 7 7 9 11 := by
  refine ⟨q_7_7_9, by decide, resolves_of_check _ ?_ (by decide)⟩
  simp [q_7_7_9, Legal]

def q_7_8_8 : List Word := [(0, 0, 0), (1, 1, 1), (1, 2, 2), (2, 3, 3), (0, 4, 4), (3, 5, 5), (4, 5, 1), (5, 6, 0), (6, 6, 1), (3, 3, 6), (2, 4, 2)]
theorem upper_7_8_8 : HasResolvingList 7 8 8 11 := by
  refine ⟨q_7_8_8, by decide, resolves_of_check _ ?_ (by decide)⟩
  simp [q_7_8_8, Legal]

theorem eight_upper_bounds : EightUpperBounds :=
  ⟨upper_6_6_10,
    upper_6_7_9,
    upper_6_8_8,
    upper_7_7_8,
    upper_6_7_10,
    upper_6_8_9,
    upper_7_7_9,
    upper_7_8_8⟩

#print axioms eight_upper_bounds

end GJReview

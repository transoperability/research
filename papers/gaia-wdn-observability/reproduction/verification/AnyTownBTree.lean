-- Constructive O(log N) kernel verification for AnyTown (N=71, k=23)
inductive BTree (α : Type) where
  | leaf : List α → BTree α
  | node : Nat → BTree α → BTree α → BTree α

def BTree.size : BTree α → Nat
  | .leaf xs => xs.length
  | .node sz _ _ => sz

def mkNode (l r : BTree α) : BTree α := .node (l.size + r.size) l r

def BTree.getD [Inhabited α] : BTree α → Nat → α
  | .leaf xs, idx => xs.getD idx default
  | .node _ l r, idx => if idx < l.size then l.getD idx else r.getD (idx - l.size)

def adjM : BTree (List Nat) := (mkNode (mkNode (mkNode (.leaf [[0, 46, 47], [1, 46, 57], [2, 46, 58], [3, 46, 65], [4, 47, 48], [5, 47, 49], [6, 47, 58], [7, 47, 59]]) (mkNode (.leaf [[8, 48, 49], [9, 49, 53], [10, 49, 60], [11, 53, 54]]) (.leaf [[12, 53, 60], [13, 53, 61], [14, 53, 62], [15, 54, 55], [16, 55, 56]]))) (mkNode (mkNode (.leaf [[17, 55, 62], [18, 56, 57], [19, 57, 62], [20, 57, 63]]) (.leaf [[21, 58, 59], [22, 58, 63], [23, 58, 64], [24, 59, 60], [25, 59, 64]])) (mkNode (.leaf [[26, 59, 66], [27, 60, 61], [28, 60, 64], [29, 61, 62]]) (.leaf [[30, 61, 63], [31, 61, 64], [32, 62, 63], [33, 62, 67], [34, 63, 64]])))) (mkNode (mkNode (mkNode (.leaf [[35, 66, 69], [36, 67, 70], [37, 49, 50], [38, 50, 51]]) (.leaf [[39, 51, 52], [40, 51, 53], [41, 52, 53], [42, 56, 62], [43, 65, 68]])) (mkNode (.leaf [[44, 65, 68], [45, 65, 68], [0, 1, 2, 3], [0, 4, 5, 6, 7]]) (.leaf [[4, 8], [5, 8, 9, 10, 37], [37, 38], [38, 39, 40], [39, 41]]))) (mkNode (mkNode (.leaf [[9, 11, 12, 13, 14, 40, 41], [11, 15], [15, 16, 17], [16, 18, 42]]) (.leaf [[1, 18, 19, 20], [2, 6, 21, 22, 23], [7, 21, 24, 25, 26], [10, 12, 24, 27, 28], [13, 27, 29, 30, 31]])) (mkNode (.leaf [[14, 17, 19, 29, 32, 33, 42], [20, 22, 30, 32, 34], [23, 25, 28, 31, 34], [3, 43, 44, 45]]) (.leaf [[26, 35], [33, 36], [43, 44, 45], [35], [36]])))))
def adjMbar : BTree (List Nat) := (mkNode (mkNode (mkNode (.leaf [[46, 47], [46, 57], [46, 58], [46, 65], [47, 48], [47, 49], [47, 58], [47, 59]]) (mkNode (.leaf [[48, 49], [49, 53], [49, 60], [53, 54]]) (.leaf [[53, 60], [53, 61], [53, 62], [54, 55], [55, 56]]))) (mkNode (mkNode (.leaf [[55, 62], [56, 57], [57, 62], [57, 63]]) (.leaf [[58, 59], [58, 63], [58, 64], [59, 60], [59, 64]])) (mkNode (.leaf [[59, 66], [60, 61], [60, 64], [61, 62]]) (.leaf [[61, 63], [61, 64], [62, 63], [62, 67], [63, 64]])))) (mkNode (mkNode (mkNode (.leaf [[66, 69], [67, 70], [49, 50], [50, 51]]) (.leaf [[51, 52], [51, 53], [52, 53], [56, 62], [65, 68]])) (mkNode (.leaf [[65, 68], [65, 68], [0, 1, 2, 3], [0, 4, 5, 6, 7]]) (.leaf [[4, 8], [5, 8, 9, 10, 37], [37, 38], [38, 39, 40], [39, 41]]))) (mkNode (mkNode (.leaf [[9, 11, 12, 13, 14, 40, 41], [11, 15], [15, 16, 17], [16, 18, 42]]) (.leaf [[1, 18, 19, 20], [2, 6, 21, 22, 23], [7, 21, 24, 25, 26], [10, 12, 24, 27, 28], [13, 27, 29, 30, 31]])) (mkNode (.leaf [[14, 17, 19, 29, 32, 33, 42], [20, 22, 30, 32, 34], [23, 25, 28, 31, 34], [3, 43, 44, 45]]) (.leaf [[26, 35], [33, 36], [43, 44, 45], [35], [36]])))))
def sensors : List Nat := [2, 6, 8, 11, 12, 13, 14, 17, 18, 20, 21, 23, 24, 25, 29, 31, 32, 34, 40, 41, 43, 45, 61]
def rankM : BTree Nat := (mkNode (mkNode (mkNode (.leaf [46, 30, 0, 33, 8, 47, 0, 38]) (mkNode (.leaf [0, 10, 31, 0]) (.leaf [0, 0, 0, 11, 12]))) (mkNode (mkNode (.leaf [0, 0, 25, 0]) (.leaf [0, 14, 0, 0, 0])) (mkNode (.leaf [34, 28, 16, 0]) (.leaf [15, 0, 0, 32, 0])))) (mkNode (mkNode (mkNode (.leaf [18, 19, 48, 29]) (.leaf [9, 0, 0, 13, 0])) (mkNode (.leaf [17, 0, 35, 37]) (.leaf [39, 20, 44, 6, 7]))) (mkNode (mkNode (.leaf [1, 21, 3, 23]) (.leaf [24, 26, 27, 22, 0])) (mkNode (.leaf [2, 5, 4, 36]) (.leaf [40, 41, 45, 42, 43])))))
def drvM  : BTree Nat := (mkNode (mkNode (mkNode (.leaf [46, 57, 2, 65, 48, 47, 6, 7]) (mkNode (.leaf [8, 53, 60, 11]) (.leaf [12, 13, 14, 54, 55]))) (mkNode (mkNode (.leaf [17, 18, 19, 20]) (.leaf [21, 58, 23, 24, 25])) (mkNode (.leaf [66, 27, 64, 29]) (.leaf [63, 31, 32, 62, 34])))) (mkNode (mkNode (mkNode (.leaf [69, 70, 49, 51]) (.leaf [52, 40, 41, 56, 43])) (mkNode (.leaf [68, 45, 1, 6]) (.leaf [8, 9, 38, 40, 41]))) (mkNode (mkNode (.leaf [13, 11, 17, 16]) (.leaf [18, 22, 24, 12, 61])) (mkNode (.leaf [14, 32, 31, 3]) (.leaf [26, 33, 43, 35, 36])))))
def rankMb : BTree Nat := (mkNode (mkNode (mkNode (.leaf [48, 47, 0, 38, 17, 46, 0, 43]) (mkNode (.leaf [0, 19, 44, 0]) (.leaf [0, 0, 0, 20, 21]))) (mkNode (mkNode (.leaf [0, 0, 45, 0]) (.leaf [0, 23, 0, 0, 0])) (mkNode (.leaf [39, 37, 25, 0]) (.leaf [24, 0, 0, 40, 0])))) (mkNode (mkNode (mkNode (.leaf [27, 28, 42, 36]) (.leaf [18, 0, 0, 22, 0])) (mkNode (.leaf [26, 0, 29, 31]) (.leaf [41, 32, 34, 14, 15]))) (mkNode (mkNode (.leaf [1, 33, 3, 16]) (.leaf [4, 6, 8, 10, 0])) (mkNode (.leaf [2, 5, 7, 30]) (.leaf [9, 11, 35, 12, 13])))))
def drvMb  : BTree Nat := (mkNode (mkNode (mkNode (.leaf [46, 57, 2, 65, 48, 49, 6, 59]) (mkNode (.leaf [8, 53, 60, 11]) (.leaf [12, 13, 14, 54, 55]))) (mkNode (mkNode (.leaf [17, 18, 62, 20]) (.leaf [21, 58, 23, 24, 25])) (mkNode (.leaf [66, 61, 64, 29]) (.leaf [63, 31, 32, 67, 34])))) (mkNode (mkNode (mkNode (.leaf [69, 70, 50, 51]) (.leaf [52, 40, 41, 56, 43])) (mkNode (.leaf [68, 45, 1, 6]) (.leaf [4, 9, 37, 40, 41]))) (mkNode (mkNode (.leaf [13, 11, 17, 42]) (.leaf [19, 22, 25, 27, 61])) (mkNode (.leaf [14, 20, 23, 3]) (.leaf [26, 33, 43, 35, 36])))))

def checkNode (adj : BTree (List Nat)) (sens : List Nat) (rk drv : BTree Nat) (v : Nat) : Bool :=
  if sens.contains v then true
  else
    let i := drv.getD v
    let rv := rk.getD v
    let nbrs := adj.getD i
    nbrs.contains v && nbrs.all fun u => u == v || rk.getD u < rv

def checkSlice (start count : Nat) (adj : BTree (List Nat)) (sens : List Nat) (rk drv : BTree Nat) : Bool :=
  (List.range count).all fun k => checkNode adj sens rk drv (start + k)

theorem witness_len : sensors.length = 23 := by decide
theorem witness_nodup : sensors.Nodup := by decide
theorem m_slice_0 : checkSlice 0 40 adjM sensors rankM drvM = true := by decide
theorem m_slice_40 : checkSlice 40 31 adjM sensors rankM drvM = true := by decide
theorem mb_slice_0 : checkSlice 0 40 adjMbar sensors rankMb drvMb = true := by decide
theorem mb_slice_40 : checkSlice 40 31 adjMbar sensors rankMb drvMb = true := by decide
#print axioms witness_len
#print axioms m_slice_0
#print axioms mb_slice_0

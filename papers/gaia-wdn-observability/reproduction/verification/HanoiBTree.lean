-- Constructive O(log N) kernel verification for Hanoi (N=66, k=4)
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

def adjM : BTree (List Nat) := (mkNode (mkNode (mkNode (.leaf [[0, 34, 65], [1, 34, 35], [2, 35, 36], [3, 36, 37], [4, 37, 38], [5, 38, 39], [6, 39, 40], [7, 40, 41]]) (.leaf [[8, 41, 42], [9, 42, 43], [10, 43, 44], [11, 44, 45], [12, 42, 46], [13, 46, 47], [14, 47, 48], [15, 48, 49]])) (mkNode (.leaf [[16, 49, 50], [17, 50, 51], [18, 35, 51], [19, 35, 52], [20, 52, 53], [21, 53, 54], [22, 52, 55], [23, 55, 56]]) (mkNode (.leaf [[24, 56, 57], [25, 57, 58], [26, 58, 59], [27, 48, 59]]) (.leaf [[28, 55, 60], [29, 60, 61], [30, 61, 62], [31, 62, 63], [32, 63, 64]])))) (mkNode (mkNode (.leaf [[33, 57, 64], [0, 1], [1, 2, 18, 19], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]]) (.leaf [[7, 8], [8, 9, 12], [9, 10], [10, 11], [11], [12, 13], [13, 14], [14, 15, 27]])) (mkNode (.leaf [[15, 16], [16, 17], [17, 18], [19, 20, 22], [20, 21], [21], [22, 23, 28], [23, 24]]) (mkNode (.leaf [[24, 25, 33], [25, 26], [26, 27], [28, 29]]) (.leaf [[29, 30], [30, 31], [31, 32], [32, 33], [0]])))))
def adjMbar : BTree (List Nat) := (mkNode (mkNode (mkNode (.leaf [[34, 65], [34, 35], [35, 36], [36, 37], [37, 38], [38, 39], [39, 40], [40, 41]]) (.leaf [[41, 42], [42, 43], [43, 44], [44, 45], [42, 46], [46, 47], [47, 48], [48, 49]])) (mkNode (.leaf [[49, 50], [50, 51], [35, 51], [35, 52], [52, 53], [53, 54], [52, 55], [55, 56]]) (mkNode (.leaf [[56, 57], [57, 58], [58, 59], [48, 59]]) (.leaf [[55, 60], [60, 61], [61, 62], [62, 63], [63, 64]])))) (mkNode (mkNode (.leaf [[57, 64], [0, 1], [1, 2, 18, 19], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]]) (.leaf [[7, 8], [8, 9, 12], [9, 10], [10, 11], [11], [12, 13], [13, 14], [14, 15, 27]])) (mkNode (.leaf [[15, 16], [16, 17], [17, 18], [19, 20, 22], [20, 21], [21], [22, 23, 28], [23, 24]]) (mkNode (.leaf [[24, 25, 33], [25, 26], [26, 27], [28, 29]]) (.leaf [[29, 30], [30, 31], [31, 32], [32, 33], [0]])))))
def sensors : List Nat := [8, 23, 29, 44]
def rankM : BTree Nat := (mkNode (mkNode (mkNode (.leaf [10, 12, 54, 55, 25, 21, 13, 1]) (.leaf [0, 22, 14, 2, 26, 27, 28, 29])) (mkNode (.leaf [30, 31, 32, 23, 15, 3, 16, 0]) (mkNode (.leaf [4, 17, 18, 19]) (.leaf [5, 0, 6, 7, 8])))) (mkNode (mkNode (.leaf [9, 56, 40, 57, 58, 59, 60, 61]) (.leaf [33, 24, 20, 0, 11, 34, 35, 36])) (mkNode (.leaf [37, 38, 39, 41, 42, 43, 44, 45]) (mkNode (.leaf [46, 47, 48, 49]) (.leaf [50, 51, 52, 53, 62])))))
def drvM  : BTree Nat := (mkNode (mkNode (mkNode (.leaf [65, 34, 35, 36, 38, 39, 40, 41]) (.leaf [8, 43, 44, 45, 42, 46, 47, 48])) (mkNode (.leaf [49, 50, 51, 52, 53, 54, 55, 23]) (mkNode (.leaf [56, 57, 58, 59]) (.leaf [60, 29, 61, 62, 63])))) (mkNode (mkNode (.leaf [64, 1, 18, 2, 3, 4, 5, 6]) (.leaf [8, 9, 10, 44, 11, 12, 13, 14])) (mkNode (.leaf [15, 16, 17, 19, 20, 21, 22, 23]) (mkNode (.leaf [24, 25, 26, 28]) (.leaf [29, 30, 31, 32, 0])))))
def rankMb : BTree Nat := (mkNode (mkNode (mkNode (.leaf [12, 34, 61, 62, 53, 49, 35, 3]) (.leaf [0, 50, 36, 4, 54, 55, 56, 57])) (mkNode (.leaf [58, 59, 60, 51, 37, 5, 38, 0]) (mkNode (.leaf [6, 39, 40, 41]) (.leaf [7, 0, 8, 9, 10])))) (mkNode (mkNode (.leaf [11, 42, 20, 43, 44, 45, 46, 47]) (.leaf [48, 13, 1, 0, 2, 14, 15, 16])) (mkNode (.leaf [17, 18, 19, 21, 22, 23, 24, 25]) (mkNode (.leaf [26, 27, 28, 29]) (.leaf [30, 31, 32, 33, 52])))))
def drvMb  : BTree Nat := (mkNode (mkNode (mkNode (.leaf [65, 34, 35, 36, 38, 39, 40, 41]) (.leaf [8, 43, 44, 45, 42, 46, 47, 48])) (mkNode (.leaf [49, 50, 51, 52, 53, 54, 55, 23]) (mkNode (.leaf [56, 57, 58, 59]) (.leaf [60, 29, 61, 62, 63])))) (mkNode (mkNode (.leaf [64, 1, 18, 2, 3, 4, 5, 6]) (.leaf [7, 9, 10, 44, 11, 12, 13, 14])) (mkNode (.leaf [15, 16, 17, 19, 20, 21, 22, 23]) (mkNode (.leaf [24, 25, 26, 28]) (.leaf [29, 30, 31, 32, 0])))))

def checkNode (adj : BTree (List Nat)) (sens : List Nat) (rk drv : BTree Nat) (v : Nat) : Bool :=
  if sens.contains v then true
  else
    let i := drv.getD v
    let rv := rk.getD v
    let nbrs := adj.getD i
    nbrs.contains v && nbrs.all fun u => u == v || rk.getD u < rv

def checkSlice (start count : Nat) (adj : BTree (List Nat)) (sens : List Nat) (rk drv : BTree Nat) : Bool :=
  (List.range count).all fun k => checkNode adj sens rk drv (start + k)

theorem witness_len : sensors.length = 4 := by decide
theorem witness_nodup : sensors.Nodup := by decide
theorem m_slice_0 : checkSlice 0 40 adjM sensors rankM drvM = true := by decide
theorem m_slice_40 : checkSlice 40 26 adjM sensors rankM drvM = true := by decide
theorem mb_slice_0 : checkSlice 0 40 adjMbar sensors rankMb drvMb = true := by decide
theorem mb_slice_40 : checkSlice 40 26 adjMbar sensors rankMb drvMb = true := by decide
#print axioms witness_len
#print axioms m_slice_0
#print axioms mb_slice_0

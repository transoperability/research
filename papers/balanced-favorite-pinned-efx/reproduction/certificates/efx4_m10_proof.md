# Certificate & Algebraic Summary — `ETHOS-LEX-efx-goods-4agents-m10`

The strict-favorite perturbation in the accompanying paper strengthens the balanced obstruction. Statements about unfinished searches below describe the reported runs.

## Theorem 1 (Weak Top-Pinned Balanced `(2,2,3,3)` Breakdown at `m = 10`)
Let `M_L5` be the `4 x 10` matrix:
- Row `0`: `[2, 2, 2, 2, 0, 2, 1, 0, 0, 1]`
- Row `1`: `[1, 1, 1, 1, 0, 0, 1, 0, 0, 1]`
- Row `2`: `[2, 2, 2, 2, 0, 0, 2, 1, 0, 2]`
- Row `3`: `[2, 2, 2, 2, 0, 2, 1, 0, 0, 1]`

Every agent `i in {0,1,2,3}` attains its global maximum on good `i` (`v_i(i) >= v_i(g)` for all `g`). Exhaustive verification of all `C(4,2) * 6 * 5 * C(4,2) = 1,080` balanced `(2,2,3,3)` partitions satisfying `i in B_i` shows **zero (`0 / 1,080`)** are `EFX_0`. In contrast, exhaustive enumeration over all `4^{10} = 1,048,576` partitions finds `4,404` `EFX_0` allocations, witnessed explicitly by the asymmetric `(1,2,2,5)` allocation `B_0 = {0}`, `B_1 = {2,3}`, `B_2 = {4,6,7,8,9}`, `B_3 = {1,5}`.

## Theorem 2 (Exact Canonical Branch & Cube Expansion `m = 9` -> `m = 10`)
Under symmetry reduction `b_0 = 0 <= b_1 <= b_2 <= b_3 <= m - 1` and second-best choices `s_i in {0..m-1} \ {b_i}` (`s_i <= s_j` whenever `b_i = b_j`):
- At `m = 9`: `165` branches (`56` distinct nonzero + `109` tied/zero), `36,152` canonical `(b, s)` cubes.
- At `m = 10`: `220` branches (`84` distinct nonzero + `136` tied/zero), `64,344` canonical `(b, s)` cubes (`1,650 + 36,450 + 26,244`, growth `1.7798x`).

## Theorem 3 (Sparse Diagonal Witness & `m = 10` Bundle-Size Bifurcation)
Exhaustive bitmask verification (`4^{10}`) confirms:
- `vA_10_tail94`: `6,720` `EFX_0` allocations, `100%` assigning good `0` to `{0}`.
- `vB_10_tail1097`: `14,880` `EFX_0` allocations, `100%` assigning good `0` to a size-`2` bundle.
- `vA_10_tail0`: `1,680` `EFX_0` allocations, `100%` assigning good `0` to `{0}` (matching `m=9` `v^A_9`).
- `M_diag10 = [[1,1,0,0,0,0,0,0,0,0], [4,3,2,2,1,0,0,0,0,0], [2,2,1,1,0,0,0,0,0,0], [4,4,3,3,2,0,0,0,0,0]]`: **`334 / 1,048,576 (0.03185%)`** `EFX_0` allocations, `100%` placing good `0` in `{0}` (explicit witness `[{0}, {3,5,6,7,8,9}, {2,4}, {1}]`).

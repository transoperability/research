# Structural Mapping v1 — EFX_0 for n = 4 Additive Agents and m = 10 Goods

The strict-favorite perturbation in the accompanying paper strengthens the balanced obstruction. Statements about unfinished searches below describe the reported runs.

- **Target:** `ETHOS-LEX-efx-goods-4agents-m10`
- **Status:** `held / mapped` (Complete `EFX_0` existence for `n=4, m<=10` was claimed by Li, `arXiv:2612.36871v1`, 22 Dec 2026 — partially computer-assisted, not yet independently verified)
- **Primary Reference:** Alkassar–Fouz–Mehlhorn (`arXiv:2608.08590v1`), closing `n=4, m <= 9` via `165 = 56 + 109` branches and `36,152` canonical `(b, s)` cubes.

---

## 1. Exact m = 9 Calibration & m = 10 Combinatorial Growth

| Regime | Canonical Branches `(b0=0 <= b1 <= b2 <= b3)` | Distinct Nonzero `0 < b1 < b2 < b3` | Remaining Solver Branches | Canonical `(b, s)` Cubes | Factor vs `m=9` |
|---|---:|---:|---:|---:|---:|
| `m = 9` | `165` | `56` | `109` | `36,152` | `1.0000x` |
| `m = 10` | `220` | `84` | `136` | `64,344` | `1.7798x` |

Sub-enumeration matches `arXiv:2608.08590v1` §2–§4 identically:
- `m = 9`: `9*120 + 72*288 + 28*512 = 1,080 + 20,736 + 14,336 = 36,152`
- `m = 10`: `10*C(11,3) + 90*C(10,2)*9 + C(9,2)*9^3 = 1,650 + 36,450 + 26,244 = 64,344`

### Paper §7 `m = 9` Positive Controls (Verified Exhaustively across `4^9 = 262,144` Allocations)
- `v^A_9 = [9200, 120, 100, 99, 98, 97, 96, 95, 95]`: **`1,680`** `EFX_0` allocations; `100%` (`1,680/1,680`) assign good `0` to a size-`1` singleton bundle.
- `v^B_9 = [1200, 1110, 1099, 1099, 1099, 1099, 1098, 1098, 1098]`: **`5,544`** `EFX_0` allocations; `100%` (`5,544/5,544`) assign good `0` to a size-`2` paired bundle.

---

## 2. Structural Breakdown of Lemma 5 `(2,2,3,3)` Balanced Top-Pinned Template at `m = 10`

At `m = 9`, Lemma 5 resolves every valuation profile where the four agents have four distinct favorite goods (`g_i = i`) inside balanced `(2,2,2,3)` bundles keeping `g_i in B_i`.
Extending `m = 10` naively to the balanced `(2,2,3,3)` top-pinned template (`1,080` candidates with `g_i in B_i` and `(|B_0|,|B_1|,|B_2|,|B_3|)` permuting `(2,2,3,3)`) **FAILS** under weak favorite tie condition `v_i(g_i) >= v_i(g)`:

```text
M_L5 = [
  [2, 2, 2, 2, 0, 2, 1, 0, 0, 1],
  [1, 1, 1, 1, 0, 0, 1, 0, 0, 1],
  [2, 2, 2, 2, 0, 0, 2, 1, 0, 2],
  [2, 2, 2, 2, 0, 2, 1, 0, 0, 1],
]
```

Verified facts (`verify_efx4_m10_20261201.py`):
1. `v_i(i) >= v_i(g)` holds for all `i in {0..3}` and `g in {0..9}`.
2. **`0 / 1,080`** top-pinned `(2,2,3,3)` allocations are `EFX_0`.
3. Across all `4^{10} = 1,048,576` partitions, `M_L5` admits **`4,404`** `EFX_0` allocations (`good 0` bundle sizes `{1: 48, 2: 3684, 3: 312, 4: 342, 5: 18}`), including the explicit unbalanced asymmetric witness `({0}, {2,3}, {4,6,7,8,9}, {1,5})` of shape `(1,2,2,5)` where agents `1, 2, 3` do NOT receive `g_1, g_2, g_3`.
4. Note on scope: within a 25s CP-SAT CEGIS budget (`it=373, 319, 313`), neither strict `v_i(i) > v_i(g)` on `(2,2,3,3)` nor unrestricted `4^6 = 4,096` top-pinned partitions broke; whether strict favorite inequality preserves balanced `(2,2,3,3)` closure at `m=10` remains open (`C2`).

---

## 3. Diagonal `(0,0,0)/(1,1,1)` Cube Analysis (`m = 6..10`)

In normalized descending cubes (`b = (0,0,0,0)`, `s = (0/1, 1, 1, 1)`):
- **`m = 6` exact hitting set (`12` allocations):** CP-SAT CEGIS over `[0..400]` integers proved every normalized diagonal valuation at `m=6` is hit by an explicit 12-allocation finite cover (`diag_m6_cegis_hitting_set` in `witnesses_efx4_m10.json`, cross-checked on `200/200` deterministic probes).
- **Important normalization trap discovered:** Pinning good `0` to agent `0` (`g_0 -> agent 0`) is **FALSE** under asymmetric valuations even along `b=(0,0,0,0)` (agent `0` can be given `{}` or forced to cede `0` when valuation scales differ). Full `4^m` search is mandatory.
- **Lifted `m = 10` §7 Bifurcation:**
  - `vA_10_tail94`: `6,720 / 1,048,576 (0.6409%)` `EFX_0`, `100%` good `0` singleton `{0}`.
  - `vB_10_tail1097`: `14,880 / 1,048,576 (1.4191%)` `EFX_0`, `100%` good `0` size-`2`.
  - `vA_10_tail0`: `1,680 / 1,048,576 (0.1602%)` `EFX_0`, `100%` good `0` singleton `{0}` (appending zero good `9` prevents merging `{0, 9}` because `{0, 9} \ {9} = {0}`).
- **Minimal-Support `m = 10` Sparse Diagonal Witness (`0.03185%` Survival):**
  ```text
  M_diag10 = [
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [4, 3, 2, 2, 1, 0, 0, 0, 0, 0],
    [2, 2, 1, 1, 0, 0, 0, 0, 0, 0],
    [4, 4, 3, 3, 2, 0, 0, 0, 0, 0],
  ]
  ```
  Only **`334 / 1,048,576 (0.03185%)`** allocations are `EFX_0` (`100%` placing good `0` in singleton `{0}`, e.g. `({0}, {3,5,6,7,8,9}, {2,4}, {1})`).

---

## 4. External Existence Claim & Next Recommended Frontier

Global universal `EFX_0` existence for `(n=4, m<=10)` additive valuations was claimed by Yaqiao Li (`arXiv:2612.36871v1`, 22 Dec 2026; partially computer-assisted, not yet independently verified). Independently verifying that proof (and arbitrary `m` existence) remains open. Prior exploratory probes found (`0` global counterexamples found across `2,000` normalized diagonal probes, `20,000` distinct-favorite probes, and `171`-iter `m=10` diagonal CEGIS). Closing `m = 10` at paper strength requires either:
1. Testing/proving `Lemma 5 (strict v_i(i) > v_i(g))` over unbalanced `4^6` top-pinned shapes (`136` remaining branches, `64,344` `(b,s)` cubes), or
2. Exhausting the sparse asymmetric corner `M_diag10` family (`k <= 5` nonzero goods) with exact LP/MIP CEGIS (`BOS 후보` multi-hour track).

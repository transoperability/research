# Structural Mapping v1 — Erdős–Szekeres `ES(7) = 33` (`arXiv:2512.24061v1` §8 Parity Reduction & Anchored Certificates)

- **Target:** `MATHEMATICA-erdos-szekeres-es7` (`ES(7) = 33`)
- **Status:** `held / mapped` (Global `ES(7) = 33` remains **C3 OPEN**; Dumitru §8 Future Work `(1)-(2)` implemented and benchmarked at `18.96x` speedup + `drat-trim s VERIFIED` on `5^6, w=[0,4,4,4,4,4]`)
- **Primary Reference:** Bogdan Dumitru, *"Notes on the 33-point Erdős–Szekeres problem"*, `arXiv:2512.24061v1` (2025-12-30).

---

## 1. Exact 4-Set Parity-XOR Reduction Theorem & Signotope Symmetry Reduction

Let $q = (a < b < c < d)$ be any 4 points in general position with cyclic triple signs
$$(\ell_0, \ell_1, \ell_2, \ell_3) = (\chi(a,b,c), \chi(b,c,d), \chi(c,d,a), \chi(d,a,b)) \in \{+,-\}^4.$$

1. **Parity Dichotomy:** All `6` convex cyclic patterns (`++++, ----, ++--, --++, -++-, +--+`) have **even** Hamming weight (`0, 2, 4`), whereas all `8` non-convex patterns have **odd** Hamming weight (`1, 3`). The only remaining two even-weight strings (`+-+-`, `-+-+`) are geometrically **unrealizable**.
2. **Coarse 1-Bit Encoding (`coarse8` — Answers Dumitru §8 Direction 1 & 2):**
   Replace Dumitru's `14` selector variables and `71` clauses per 4-set (`es_sat_gen.py`) with **`1` coarse variable** $y_q$ and **`8` clauses per 4-set** (`6` length-5 clauses forbidding `y_q = 1` on convex patterns + `2` length-4 clauses forbidding `+-+-` and `-+-+`). Any `k`-set exclusion shrinks from length $8\binom{k}{4}$ to length $\binom{k}{4}$ (`280 -> 35` for `k=7`).
3. **Exact `x`-Sorted Signotope Form (`sig_12`):** Under $x$-coordinate sorting $0 < 1 < \dots < n-1$, $(x_1,x_2,x_3,x_4) = (\chi(a,b,c),\chi(a,b,d),\chi(a,c,d),\chi(b,c,d))$ satisfies `8` ternary monotonicity clauses (`no 010/101`), and $q$ is convex iff `(x_1 == x_4) OR (x_2 != x_3)`, cutting 4-set convexity to **`4` ternary clauses** (`12` ternary clauses total per 4-set, eliminating `P(n,5)/3` AX5 clauses and `n!` permutation symmetry simultaneously).
4. **Planar Radial Tie-Break (`lex0`):** Fixing extreme hull vertex `0` and ordering `1..n-1` CCW around `0` (`chi(0,i,j)=+` for `1 <= i < j < n`) drops unanchored `ES(5) = 9` from `> 30s TIMEOUT` (`dumitru14` / `coarse8` / `ax5_full`) to **`0.006–0.010s UNSAT + DRAT VERIFIED`** (`> 3,000x` collapse).

---

## 2. Exact Size & Head-to-Head Runtime Benchmarks (`kissat --plain` + `drat-trim`)

### A. Anchored `(n=33, k=7)` Table 1 Comparison
| Configuration (`n=33, k=7`) | `dumitru14` Vars / Clauses (Paper Time) | `coarse8` Vars / Clauses | `coarse8` `kissat --plain` | `drat-trim` Verification | Speedup vs Paper |
|---|---:|---:|---:|---|---:|
| `5^6, w=[0,4,4,4,4,4]` | `578,336` / `16,671,498` (`2,500s`) | **`46,376`** (`12.47x` ↓) / `14,093,538` (`1.1 GB`) | **`131.82s` UNSAT** (`173,702` confl) | **`s VERIFIED`** (`81.737s`, `37 MB`, `103,057` core = `0.731%`, `0 RAT`) | **`~18.96x`** |
| `4,3,3,5,4,6,3,4, w=[0,2,2,4,1,1,1,1]` | `578,336` / `16,671,554` (`3,150s`) | **`46,376`** / `14,093,594` | `UNKNOWN` at `180s` (`172.57s`, `146,582` confl) | — | *heavy-tail* |

### B. Controlled Calibration & Ablation (`ES(4..6)`, `100% DRAT s VERIFIED`)
| Case | `dumitru14` | `coarse8` | `coarse16` | `sig_12` |
|---|---:|---:|---:|---:|
| `ES(5) n=9` (no `lex0`) | `TIMEOUT 30s` | `TIMEOUT 30s` | `TIMEOUT 30s` | **`0.011s` UNSAT** (`210` vars, `1,638` cl, `DRAT` + pure-Python `LRAT 2287` steps) |
| `ES(5) n=9` (`+ lex0`) | `0.010s` (`311` confl) | **`0.007s`** (`420` confl) | **`0.006s`** (`342` confl) | — |
| `ES(6) n=16` (SAT witness) | `0.09s` (`679` confl) | `0.06s` (`550` confl) | `0.05s` (`340` confl) | **`0.023s`** (`1,126` confl) |
| `ES(6) h=[5,5,5], w=[0,4,4]` | `0.064s` (`1` confl) | **`0.033s`** (`1` confl) | `0.037s` | — |
| `ES(6) h=[4,4,4,4], w=[0,3,3,3]` | `0.157s` (`649` confl) | **`0.059s`** (`773` confl) | `0.062s` (`684` confl) | — |
| `ES(6) h=[4,4,4,4], w=[0,1,1,1]` | `0.986s` (`5,263` confl) | **`0.216s`** (`4,136` confl, **`4.56x`**) | `0.246s` (`4,667` confl) | — |
| `ES(6) h=[3,3,3,3,3], w=[0,1,1,1,1]` | `0.870s` (`7,872` confl) | **`0.259s`** (`5,984` confl, **`3.36x`**) | `0.274s` (`6,385` confl) | — |

---

## 3. Planar Integer Lower Bounds (`Z^2`, Exact General Position)
Explicit integer-coordinate Erdős–Szekeres sets (`witnesses_es7.json`, verified in `0.12s` under `/usr/bin/python3 -I -B -O`):
- `P_8`: `8` points, `0` collinear triples, `56/56` 5-subsets non-convex (`max_convex_k = 4`, proving `ES(5) >= 9`).
- `P_16`: `16` points, `0` collinear triples, `8,008/8,008` 6-subsets non-convex (`max_convex_k = 5`, proving `ES(6) >= 17`).
- `P_32`: `32` points, `0` collinear triples across all `4,960` triples, `max_convex_k = 6` (`0` convex 7-gons, proving `ES(7) >= 33`).
- `NEGATIVE_CONTROL_P9`: appending 1 steep point triggers `max_convex_k >= 5`.

## 4. Open Frontier (`C3 OPEN`)
Global `ES(7) = 33` across all convex-layer decompositions (`n=33, k=7`) remains **`C3 OPEN`**, as the `16.67M -> 14.09M` clause pool is dominated by the `9,493,440` reduced `AX5` clauses (note `5^6` heavy-tail vs `4,3,3,5,4,6,3,4` `180s UNKNOWN`). Future closure requires either exhaustive symmetry-complete outer-layer partitioning (`lex_rem`) or signotope/monotone-layer translation eliminating the `9.49M` `AX5` overhead on `5^k` templates.

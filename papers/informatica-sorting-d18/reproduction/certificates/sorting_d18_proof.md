# Proof & Structural Certification Note — Optimal Depth `D(18)` and Minimum Size `S(18)` of `18`-Input Sorting Networks

## 1. Zero-One Principle & Benchmark Calibration
By Knuth's Zero-One Principle, a comparator network on $n$ channels sorts all real permutations iff it sorts all $2^n$ binary inputs $\{0,1\}^n$. Encoding each channel $i \in \{0,\dots,n-1\}$ across all $2^n$ vectors simultaneously as a $2^n$-bit word reduces exact verification to parallel bitwise `min`/`max` (`&` / `|`) evaluation:
- `N17L74D10` (`n=17`, `size=74`, `depth=10`): sorts $131{,}072/131{,}072$; deleting final gate fails on $1$ input (`NEGCTRL`).
- `N18L77D12` (`n=18`, `size=77`, `depth=12`): sorts $262{,}144/262{,}144$; deleting final gate fails on $2{,}474$ inputs (`NEGCTRL`).
- `N18L78D11` (`n=18`, `size=78`, `depth=11`): sorts $262{,}144/262{,}144$; deleting final gate fails on $3{,}696$ inputs (`NEGCTRL`).

## 2. Ehlers–Müller `oneDown`/`oneUp` Window Encoding & Symmetry Census
For any fixed prefix $P$ producing canonical outputs $x \in \mathrm{out}(P)$ of the form $0^a x' 1^b$, all comparators outside the active window $[a, n-b)$ leave boundary wires invariant across every subsequent layer $k$. Introducing recursive predicates
$$\mathit{oneDown}^k_{i, j} \iff \bigvee_{i < \ell \le j} g^k_{i, \ell}, \qquad \mathit{oneUp}^k_{a, i} \iff \bigvee_{a \le \ell < i} g^k_{\ell, i}$$
cuts window clause size sharply across layers `L3..L8` and `3`-layer Green-filter templates (`n17_green16`: `800` distinct / `782` unsorted / window sum `9,356`; `n18_green16_p0_17`: `1,200` / `1,181` / `14,874`; `n18_green16_p16_17`: `1,200` / `1,181` / `15,273`).

## 3. Exact `DRAT` & `LRAT` Unsatisfiability Refutations
1. **Optimal-Depth Calibration (`POSCTRL`):** Using a saturated 1-layer BZ prefix $[(i, n-1-i)]$, all sub-optimal depths `sort_n5_d4`, `sort_n6_d4`, `sort_n7_d5`, `sort_n8_d5` are refuted by `kissat --plain`, independently verified by `drat-trim` (`s VERIFIED`), and deterministically reconstructed and replayed in pure-Python `LRAT`.
2. **Depth-10 & Size-Suffix Obstructions on `n = 18`:**
   - `L6_d10`: Extending layers `1..6` (`45` gates, all `224` unsorted outputs) of `N18L78D11` to depth `10` (`4` remaining layers) is **UNSAT** (`drat-trim s VERIFIED` + pure-Python `LRAT`).
   - `L5_d10`: Extending layers `1..5` (`39` gates, `200`-vector minimal-window subset) of `N18L78D11` to depth `10` (`5` remaining layers) is **UNSAT** (`drat-trim s VERIFIED` + pure-Python `LRAT`).
   - `L7_d11_sz77`: Extending layers `1..7` (`53` gates, all `109` unsorted outputs) of `N18L78D11` to depth `11` with `<= 24` remaining gates (total `<= 77`) is **UNSAT** (`drat-trim s VERIFIED` + pure-Python `LRAT`), proving local suffix optimality `>= 25` (`>= 78` total along that `7`-layer prefix).
   - `L8_d12_sz76`: Extending layers `1..8` (`52` gates, all `102` unsorted outputs) of `N18L77D12` to depth `12` with `<= 24` remaining gates (total `<= 76`) is **UNSAT** (`drat-trim s VERIFIED` + pure-Python `LRAT`), proving local suffix optimality `>= 25` (`>= 77` total along that `8`-layer prefix).
3. **Primal Near-Miss Frontiers (`C1` / `C3 OPEN`):**
   - Dropping one gate from `N18L78D11` + bit-parallel C local search (`99,072` exact $2^{18}$-vector steps) yielded `opt_77_11_err18` (`size=77, depth=11`) sorting `262,126 / 262,144` inputs (`99.993%`, `18` unsorted).
   - `3`-layer Green filter `g18_b` (`G_8([1..8]) + G_8([9..16]) + (0,17)`) yielded a `10`-layer `86`-gate network (`g18_b_d10_720vec`) sorting `720` minimal-window / `1,119 / 1,181` canonical Green outputs and `257,958 / 262,144` binary inputs (`98.403%`), while `782` canonical vectors hit solver wallcap and unrestricted `D(18) in {10, 11}` remains genuinely **OPEN**.

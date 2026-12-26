# Exact 2-Round AES Directional Asymmetry (`1->4`, `4->1`, All 6 `2->3` Patterns) & 5-Round Single-Key Markov Cluster EDP Lower Bound

**Package ID:** `AES_2R_ASYMMETRY_AND_5R_CLUSTER` 
**Owner:** (v4.2`) · **Date:** 2026-12-05 KST 

## 1. Main Results
1. **Exact 2-Round AES Column Directional Asymmetry (`1->4` vs `4->1`):**
 - Exhaustive exact C++17 integer branch-and-bound over all $255 \times 255^4$ tuples (`50.00s` for `1->4`, `139.81s` for `4->1`) establishes:
 - Forward (`MixColumns`: `02, 03, 01, 01`): $\text{MEDP}_2(1 \to 4) = \mathbf{53 \times 2^{-34}} \approx 2^{-28.2721}$, witness `0x75 -> (0xf7, 0xd8, 0xd8, 0xb7)` (reproducing Keliher–Sui 2007).
 - Backward (`InvMixColumns`: `0e, 09, 0d, 0b`): $\text{MEDP}_2(4 \to 1) = \mathbf{49 \times 2^{-35}} \approx 2^{-29.3852}$, witness `(0xda, 0x65, 0x08, 0x0c) -> 0x2b`.
 - Because `InvMixColumns` has four distinct coefficients (`0e, 09, 0d, 0b`) whereas `MixColumns` repeats `01`, **`4 -> 1` is 2.163× rarer (`1.113 bits` stronger as a per-column upper bound)** than `1 -> 4`.
2. **Complete `6/6` Exact `2 -> 3` 2-Round AES Classification (`out_zero = 3`, covering all 24 `2->3` patterns by cyclic symmetry):**
 - Linear zero-output constraint $M[3][r_1] y_1 \oplus M[3][r_2] y_2 = 0$ collapses the sum to 1 free byte $y_0 \in \mathbb{F}_{2^8}^*$. Exhaustive C++17 search (`~58s` per pattern) shows that **only 1 of 6 patterns** (`in=(1,2)`, hitting both `0x01` entries) attains $53 \times 2^{-34}$; all other **5 of 6 patterns** are strictly bounded by $81 \times 2^{-35} \approx 2^{-28.6601}$ (`0.388 bits` stronger per column):
 - `(1, 2)`: `106 * 2^-35` (`53 * 2^-34`), witness `(0x75, 0x75) -> (0xf7, 0xd8, 0xb7)`
 - `(0, 3)`: `81 * 2^-35`, witness `(0xda, 0x65) -> (0x39, 0xc1, 0x39)`
 - `(1, 3)`: `81 * 2^-35`, witness `(0x8d, 0x01) -> (0x2f, 0x98, 0xa3)`
 - `(2, 3)`: `81 * 2^-35`, witness `(0x8d, 0x01) -> (0x9e, 0x2f, 0x2f)`
 - `(0, 1)`: `80 * 2^-35` (`5 * 2^-31`), witness `(0x8d, 0x7b) -> (0x97, 0x97, 0x73)`
 - `(0, 2)`: `80 * 2^-35` (`5 * 2^-31`), witness `(0x8d, 0x7b) -> (0xd1, 0x22, 0x97)`
3. **5-Round Single-Key `1->4->16->4->1` (26 Active S-boxes) Trail & Markov Cluster EDP Lower Bound:**
 - Explicit 26-active-S-box witness trail (`a_in=0x73 -> b_out=0x7e`, 12 `DDT=4` hits): exact Markov probability $\mathbf{2^{-170}}$.
 - Exact single-prefix `(x=0xec, v=(0x4d, 0x76, 0xad, 0xad))` column-factored sum over all `(t_0..t_3, z)`: $\mathbf{863{,}673 \times 2^{-177}} = 27{,}637{,}536 \times 2^{-182} \approx 2^{-157.2799}$ (`+12.72 bits` above the `2^-170` witness trail).
 - Summing over `921,439` disjoint `(x, v_col)` prefixes (`104.4s` C++17 `__uint128`) under the Markov assumption (independent uniform round keys) yields the rigorous partial-sum lower bound:
 $$\operatorname{EDP}_5(\texttt{0x73} \to \texttt{0x7e}) \ge \frac{2{,}486{,}669{,}413{,}020}{2^{182}} = \frac{621{,}667{,}353{,}255}{2^{180}} \approx \mathbf{2^{-140.8226}}$$
 - **Scope Boundary:** This is a Markov-model **EDP lower bound** (attacker-favorable direction), NOT a fixed-key probability claim and NOT a `MEDP_5` upper bound (security-proof direction).

## 2. Verification & Audit Status
- `verification/verify_aes_2r_asymmetry_and_5r_trail.py` (`/usr/bin/python3 -I -B -O`, `0 float`, `0 assert`, `3 NEGCTRL` PASS) independently constructs the AES S-box from $\mathbb{F}_{2^8}$ inversion and verifies all 8 two-round witnesses, the 5-round `2^-170` trail, and the `863,673 * 2^-177` single-prefix sum in `< 0.1s`.
- Independent audit by (`2026-12-05 19:10, 20:29 KST`): verified all arithmetic, prefix-disjointness, `DH=DDT/2` (`2^-182 == 2^-208`) identity, and `2^-140.8226` cluster calculation.

STATUS: COMPLETE

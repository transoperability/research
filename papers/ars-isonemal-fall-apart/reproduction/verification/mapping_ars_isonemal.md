# Mapping: `IsonemalFallApartParity.lean` <-> Isonemal Prefabrics That Fall Apart (`ARS`)

STATUS: COMPLETE

## Source Definitions (Primary Texts)
- **Grünbaum & Shephard (1988)** / **R. S. D. Thomas (2010)** (`arXiv:1006.5653`, *Designing isonemal fabrics with even genus by twills*), §2:
  - A periodic prefabric of order `n` is an `n x n` binary (warp-over-weft `1` vs weft-over-warp `0`) design on the torus `Z_n x Z_n`.
  - It **falls apart** if a proper non-empty subset of warp and weft strands can lift completely off the remaining complement (equivalently, the strand-incidence digraph has `>= 2` strongly connected components; for transitive isonemal symmetries, the strands split into two swapped blocks `C1, C2`).
  - It is **isonemal** if the planar-symmetry-plus-color-reversal group (`D_4 x Z_n^2 x Z_2`) acts transitively on all `2n` strands.
  - **Type-I (odd/even checkerboard separation):** warp set `C1_warp = {r even}`, weft set `C1_weft = {c even}` forced cells `M[2i, 2j+1] = 0`, `M[2i+1, 2j] = 1` (species 3, 6, 15_o, 19_o, 23_o of Thomas 2010 §4).
- **R. S. D. Thomas (2011)** (`arXiv:1109.2254`, *Isonemal prefabricated fabrics with no rotational symmetry*), §2–§5:
  - **Type-II (2x2 thick block separation / genus V species 37):** forced 2x2 off-diagonal blocks `M[r, c] = 0` when `r % 4 < 2` and `c % 4 >= 2`, `M[r, c] = 1` when `r % 4 >= 2` and `c % 4 < 2`.

## Formal Symbol Mapping (`scratch/IsonemalFallApartParity.lean`)
1. `transitive_two_scc_forces_even_n` (lines 60–75):
   - `n : Nat`: fabric period / order `n`.
   - `inC1 : Fin n -> Bool`: strand partition indicator on one strand family (or `Fin n`), mapping strands in component `C1` to `true` and complement `C2` to `false`.
   - `f : Fin n -> Fin n`, `hf_inj : forall x y, f x = f y -> x = y`: any injective strand symmetry (from the transitive isonemal group) swapping the two components (`hswap : forall r, inC1 (f r) = !inC1 r`).
   - Conclusion `n % 2 = 0`: equalizes `|C1| = |C2|`, proving `2 | n` universally (excluding all odd orders `n = 21, 23, ...`).
2. `type1_mod4_eq_2_impossible` (lines 147–195):
   - `n = 4 * q + 2` (`n % 4 = 2`, covering `n = 6, 10, 14, 18, 22, ...`).
   - `M : Int -> Int -> Bool` with double `n`-periodicity `_hper_r`, `hper_c` and Type-I forced cells `htype1_0`, `htype1_1`.
   - `hT11` (`T(1,1,tau=true)` diagonal shift) + `hM1` (`M1(a,b,tau)` warp-weft reflection/glide) forces a fixed cell discrepancy `M 0 c0 = !(M 0 c0)` (`False`).
   - Independently verified across ALL 2-generator `(ww in {M1, M2, Q90, Q270}, tr in {T, Hr, Hc, R180})` transitive symmetries for `n in {6, 10, 14, 18, 22}` in `verify_ars_isonemal_v1.py`.

# Proof Mapping — `XOR_BN_SCHUR_INFINITE`

STATUS: COMPLETE

- **Environment & Replay (0 `assert` statements in Python verifier):**
  - Lean `4.35.0` (`Init`-only, `0 sorryAx`, `0 native_decide`): `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/VitaXorBnSchurInfinite.lean`
  - Python `3.9.6` (pure stdlib, `0` `assert` statements; `-O` omitted): `/usr/bin/python3 -I -B verification/verify_vita_schur_infinite.py` -> `SCHUR_INFINITE_VERIFIED_OK ... negctrl=4/4`
  - Archive / Zenodo DOI is assigned downstream at the release stage; pre-release `INTAKE` verification runs directly from the sealed `SHA256SUMS` tree.

- **C1 (resultant arithmetic in Lean):** The paper's construction gives directed `5-5-XOR-BN` `1`-node controllability across odd `n >= 11` via a five-edge matching split of `M_0 = (P + I) + (I + P^2)(I + P^R)` over `Z_{2R}` (`J = I + P^R`, `J^2 = 0`) and exact bivariate `F_2[x, T = x^R]` Weinstein-Aronszajn elimination:
  - **Green-Entry Canonical Choice & Comparison Scope:** For `4t+1`, all symbolic Green entries use `c = b - a` and `epsilon = 0` (`s = 0`). `verify_vita_schur_infinite.py` compares `eval_biv(symG(c, s), R, 16) == G_num[(c + s*R) % n1]` across ALL `c in [-5..5]` and `s in {0, 1}` (`22` entries per `(is_4t3, t)` for `t in {5, 6, 7, 8}`), within that offset and parameter window. The symbolic identification for offsets outside that window is part of the argument in the paper.
  - **Two Resultants + Cofactor & Zero-Root Checks (`4t+1 >= 13`, `R = 2t`, `C = [1, 3, 2, 4, 5]`):** Lean 4 constants `cp4t1 = (11010048, 675840, 237056)`, `cn1_4t1 = (13303808, 1253376)`, `c4_4t1 = (17956864, 3850240)` encode `cp`, `cof_{0,n1}`, `cof_{0,4}` scaled by `x^16` over `F_2[x]` (`Nat` bitmasks, LSB = `x^0`). `thm_4t1_res1_exact` (`27947`), `thm_4t1_res2_exact` (`327`), `thm_4t1_res_gcd_one` (`gcd = 1`), and `thm_4t1_nondeg_and_x0` (`cof_{0,n1}(0) = 1` + coprime `T`-coefficients).
  - **Two Resultants + Cofactor & Zero-Root Checks (`4t+3 >= 11`, `R = 2t + 1`, `C = [2, 1, 3, R+3, 4]`):** Lean 4 constants `cp4t3 = (3997696, 509952, 158208)`, `cn1_4t3 = (1769472, 477184)`, `c3_4t3 = (6291456, 1982464)` encode `cp`, `cof_{0,n1}`, `cof_{0,3}` scaled by `x^16`. `thm_4t3_res_gcd_and_f4` proves `gcd(2383, 4081) = 7` (`x^2+x+1`), cofactor coprimality `f2Gcd(f2StripX c3_4t3.1, f2StripX c3_4t3.2) = 1`, `cof_{0,3} === x+1 (3) mod 7`, and zero-root `cp(0) = 1`.
  - **Order-13 `NEGCTRL-4` Rejected Split:** `build_split_rows(12, 6, [1, 3, 2, 4, 5])` tampered by `rows[0] ^= 1 << 12` (removing the incoming edge from row `0` to hub node `12`) is explicitly rejected by `check_kk_weights(13, bad_rows, 5)`.

- **C2 (polynomial identities in Lean):** `4 | k` (`m = (k-2)/2` odd), `n = 2r == 2 (mod 4)` circulant `[1, r]` + Frobenius pairs `{(2(s+j), r+2(s+j))}` satisfies `A(1)=0`, `A'(1)=1 (mod 2)`, `A(alpha)=alpha+1` bijection on `x^r = 1`:
  - **Polynomial Domain & Lean Constants:** `F_2[x]` represented as `Nat` bitmasks (`Q : Nat`, bit `j` = `x^j`). `thm_4divk_universal_diff` proves `((3 ^^^ (Q <<< 2)) <<< 2) ^^^ (3 ^^^ (Q <<< 4)) = 15` (`(x+1)^3`) for all `Q`. `thm_4divk_deriv_coprime_k4_to_12` checks `f2Gcd` of `(x A'_{s=1}, x A'_{s=2})` pairs for `k=4` (`1^^^2^^^(1<<<2)` vs `1^^^2^^^(1<<<4)`), `k=8` (`...^^^(1<<<6)` vs `...^^^(1<<<8)`), and `k=12` (`...^^^(1<<<10)` vs `...^^^(1<<<12)`).

- **Lean `#print axioms` Dependencies (`-DwarningAsError=true`):**
  - `VitaXorBnSchurInfinite.thm_4t1_res_gcd_one`: `[propext]`
  - `VitaXorBnSchurInfinite.thm_4t1_nondeg_and_x0`: `[propext]`
  - `VitaXorBnSchurInfinite.thm_4t3_res_gcd_and_f4`: `[propext]`
  - `VitaXorBnSchurInfinite.thm_4divk_universal_diff`: `[propext, Quot.sound]`
  - `VitaXorBnSchurInfinite.thm_4divk_deriv_coprime_k4_to_12`: `[propext]`

- **C3 (`OPEN`):** Unconditional `k >= 7` odd-degree `k`-matching splits and general upper bound on `s(r)` for composite `r` under `4 | k` remain outside `C1-C2` (`OPEN`).

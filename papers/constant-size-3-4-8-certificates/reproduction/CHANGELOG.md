## 1.0.5 (2027-01-02)

- **Arrival-credit identity fix (Table 1, Pillar III Monotonicity):** Corrected `V_s = v_s - d_s = V_a + w_s - delta` to `V_s = v_s - d_a = V_a + w_s`, and updated the Pillar III monotonicity derivation to `(from V_s = V_a + w_s >= tau + d_s and d_s = d_a + delta)`. This matches `checks/verify_clairvoyant_const_cert.py` (`req_w = tgt - Va + d + delta`) and Witness A (`1 -> 2` relay: `V_s = P(2) - 1 = 29/40 = v_s - d_a = V_a + w_s`, vs. erroneous `23/40`). Note: the `v1.0.4` entry below misrecorded `V_s = v_s - d_s = V_a + w_s - delta`.
- **Discriminant root bracket (Pillar III Step 3):** Tightened the positive root bracket of `f(d) = 6625 d^2 - 1590 d - 9` by 50x to `(24553/100000, 24554/100000)` using exact rationals `f(24553/100000) = -376123/80000000 < 0 < 238637/20000000 = f(24554/100000)`.
- **Prior work & Open Questions (4):** Updated the December 26, 2026 rate-limit note with the January 2, 2027 OpenAlex check (this manuscript indexed as `W7254793691` under the concept DOI; no third-party follow-up on constant-piece certificates found in the searched range).
- **Disjunction clarity (Pillar III Step 3):** Replaced `"that stronger disjunction"` with `"the two-alternative disjunction d_a <= 7/40 or q >= 4/3"`.
- **PDF engine & version metadata reconciliation:** Compiled `v1.0.5` cleanly with 3-pass `pdflatex` (`pdfTeX-1.40.24`, 0 errors, 0 warnings, 0 overfull boxes, 8 pp. A4); separately recorded the prior deposited `v1.0.4` PDF engine as `XeTeX via Tectonic (Producer: xdvipdfmx (0.1))`, CreationDate `2027-01-01 16:17 UTC (2027-01-02 01:17 KST)`. Moved `1.0.4` (`10.5281/zenodo.25871175`) to Previous versions, omitted any unminted self-DOI, and removed the trailing slash from `https://www.transoperability.com` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).
- Triple-language verifier files (`checks/verify_clairvoyant_const_cert.py`, `.c`, `.lean`) and witness checkers remain byte-identical to `v1.0.4`.

## 1.0.4 (2027-01-02)

- **Witness B notation (Section 2):** Replaced `u = 39/50, v = 61/100` with `u_a = 39/50, u_s = 61/100` to match Table 1 and the checker code.
- **Pillar III Step 3 (no-go cutoff):** Replaced the two-point discriminant check with an exact endpoint-maximum argument for the upward parabola `f(d) = 6625 d^2 - 1590 d - 9` on `[0, 491/2000]` (`f(0) = -9 < 0`, `f(491/2000) = -1747/32000 < 0`, `f(123/500) = 1557/2000 > 0`), narrowing Case B to `(491/2000, 1/4)` with contradiction `9/10 + 20(491/2000) = 581/100 = 5.81 > 5`.
- **Pillar III Monotonicity in `V_a`:** Replaced the partial derivative with the exact total derivative `dq_req/dlambda_a = -(w_req + lambda_a + 3d_a + 4*delta)/(delta + w_req)^2 < 0` accounting for `w_req = tau - V_a + d_a + delta = tau + 2d_a + delta - lambda_a`, added the trivial `w_req <= 0` case, and explicitly noted `P_boundary(q) >= P(q)`.
- **Table 1 & Pillar II:** Added `V_s = v_s - d_s = V_a + w_s - delta` explicitly in Table 1; clarified `partial q / partial w` at `w = w_req` in Pillar II.
- **Abstract & Section 4:** Clarified Lean 4 status as a recorded run and removed the post-release environment sentence.
- **AI-use statement & metadata:** Formatted the AI-use statement as `\paragraph{Use of AI tools.}` verbatim before References; aligned `RUN_RECORD.md` and `README.md` with the exact `pdflatex`-compiled PDF bytes in `SHA256SUMS`; removed the unminted self-DOI and trailing URL slash; moved v1.0.3 (`10.5281/zenodo.25773018`) to Previous versions; tightened geometry margin to `0.95in` so the manuscript stays cleanly at 8 pages with 0 errors, 0 warnings, and 0 overfull boxes (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

# Changelog

## Version 1.0.3 (December 30, 2026)
Post-release review revision (previous public versions: v1.0.2 `doi:10.5281/zenodo.25731568`, v1.0.1 `doi:10.5281/zenodo.25679696`, v1.0.0 `doi:10.5281/zenodo.25672102`; concept DOI: `doi:10.5281/zenodo.25672101`). No changes to `checks/verify_clairvoyant_const_cert.py`, C99, or Lean files.
- **Pillar III Step 3 selector bridge and Case B derivation:** Explicitly stated the imported disjunction from Lemma 6.3 of the authors' note (`d_a <= 7/40 or q >= 4/3`, matching the Lean `hsel` hypothesis), added the four-line closed derivation of the Case B contradiction (`3V_a + 17d_a <= 5` vs. `> 29/5`), and noted that `checks/pillar_scan.py` includes the weaker `lambda_a >= D` alternative which always holds in the no-go region.
- **Corollary 2 (`kappa` definition):** Defined core budget `kappa = floor((1 - 10*eta)*k) <= k` (Appendix B.2.4) in the `8L*kappa + 2h` operations bound.
- **Table 5 (intermediate cases):** Added the row `L < r <= L + 2`, shortcut reaches only `e_{a_L}` (`<= 1 + (r - L) <= 3` access, `<= 6` strict, `<= 7` general).
- **Monotonicity derivatives, `a_q < 0` justification, and `49/200` cutoff:** Added `dq_req/dw = (lambda_a + 3d_a + 3*delta)/(delta + w)^2 > 0` in Pillar II, `dP/dlambda_a = q(q - 4) < 0` and `dq_req/dlambda_a = -1/(delta + w_req) < 0` in Pillar III, explicit `a_q < 0` bounds and imported `q in [1, 3)` range in Table 1, and extended the Step 3 analytic discriminant cutoff from `6/25` to `49/200` (`-283/320 < 0`).
- **Open Questions (`Settled`):** Clarified that the monotonicity step and the `d_a > 49/200` case are argued by hand.
- **Metadata and archive records:** Synced `RUN_RECORD.md` directly to the exact packaged `.tex` and `.pdf` byte sizes and SHA-256 hashes (omitting unminted own-version DOI and non-clickable link macro), moved v1.0.2 (`doi:10.5281/zenodo.25731568`) to previous public versions, updated date to `December 30, 2026`, and regenerated `SHA256SUMS`.

## 1.0.2 — December 29, 2026

Post-release review revision (previous public versions: v1.0.1 `doi:10.5281/zenodo.25679696`, v1.0.0 `doi:10.5281/zenodo.25672102`; concept DOI: `doi:10.5281/zenodo.25672101`). No changes to `checks/verify_clairvoyant_const_cert.py`, `.c`, or `.lean` (triple-language digest `FNV1A_64=df44c887641612c3` preserved).
- **Table 1 explicit `q_req`, `P(q)`, and `disc` formulas (Must-fix 1):** Replaced prose descriptions with the explicit rational formulas matching `checks/verify_clairvoyant_const_cert.py`: `q_req = (3 w_req - lambda_a - 3 d_a)/(delta + w_req)` at `w_req = (5 - u_a^2 - 2u_a - 2u_s)/4` (using `v_s = lambda_a + w_s`), and `P(q) = a_q q^2 + b_q q + c_q` with `a_q = -(2 g_a - lambda_a + delta) < 0`, `b_q = 3(2 g_a - lambda_a) + 3(4 g_a - 3) - lambda_a - 3 d_a`, `c_q = -9(4 g_a - 3)`, and `disc = b_q^2 - 4 a_q c_q`. Added a footnote clarifying that `g_x in (3/4, 1]` applies to canonical relay profiles, excluding non-canonical boundary Witness C (`g_1 = g_2 = g_3 = 3/4`).
- **Pillar II `d_a = 0` boundary (Must-fix 2):** Explicitly closed the `d_a = 0` (`D = 0`) case: `u_a = 1` implies `[e_0, e_a]` is safe by Pillar I since `o_{0a}(0) <= 1 = ((1 + u_a)/2)^2`; thereafter `d_a > 0` and `D > 0` hold.
- **Case-by-case piece bounds and Table 4 (Recommendation 1):** Added a concise case-by-case summary at the end of the chain-collapse proof and new Table 5 (`tab:cases`) showing that `7` (strict) / `8` (general) pieces are needed only when `r = L + 3` and the shortcut reaches only `e_{a_L}`.
- **Step 3 no-go cutoff widened to `6/25` and Case B arithmetic (Recommendations 2–3):** Widened the analytic discriminant cutoff from `41/200` to `6/25` (`6625(6/25)^2 - 1590(6/25) - 9 = -9 < 0`, positive root `~0.24553`), noted explicitly that `q >= 4/3` is a hand-checked selector bridge (not machine-checked), and showed `3V_a + 17d_a >= 3(3/10 + d_a) + 17d_a = 9/10 + 20d_a > 57/10 > 5`. Noted that the triple-language verifier retains `d_cut = 41/200` to keep Python, C99, and Lean digests synchronized.
- **Table 1 `v_s` formula fix (rc2):** Replaced the inconsistent `v_s = V_a + d_a + delta + w_s - g_a` with `v_s = lambda_a + w_s`, matching the next row, `q_req`, `P(q)`, and Witness A (`v_{12} = 3/4`).
- **Corollary 2 notation unification (Optional 1) and metadata hygiene:** Unified `M = O((L + 1)/eta) = O((L + 1)/eps)` (`eta propto eps`), updated version/date to `1.0.2` / `December 29, 2026`, moved v1.0.1 DOI to previous versions, omitted any unminted own-version DOI, removed trailing slash from `https://www.transoperability.com`, and regenerated `RUN_RECORD.md` and `SHA256SUMS`.

## 1.0.1 — December 27, 2026

- Added Table 1 (`Notation and imported selector quantities`) defining every symbol used in the proof (`g_x`, `d_x`, `u_x`, `lambda_a`, `V_a`, `o_{xy}(0)`, `r_a(s)`, `delta`, `w_s`, `v_s`, `D`, `q`, `theta(q)`, `q_req`, `P(q)`, `disc`, `y`, `s`, `t`, strong credit, canonical/strict profile, and imported selector facts).
- Added the exact closed form `H_0(z) = 1 - z d_x - z(1 - z) o_{0x}(0)` along `[e_0, e_x]` in Pillar I and the explicit `delta = d_s - d_a` substitution yielding the dichotomy bound on `w_s`.
- Added the exact boundary-monotonicity identity for the Pillar III Step 3 discriminant (`P(q)` decreases by `(V_a - 3/10 - d_a) q(4 - q) + q^2 delta` away from `V_a = 3/10 + d_a`, `delta = 0`).
- Closed all boundary cases in the chain-collapse proof (`r = 0`, existence of `L` from `V_{a_0} = 0`, derivation of `r <= L + 3`, proof that `a_{r-1}` is light when `L = r >= 1`, the specific configuration needing 4 access pieces, and why strict canonical profiles need `4 + 1 + 2 = 7` pieces while general window instances add 1 initial-plateau piece for `8`).
- Expanded Corollary 2 with explicit `eta`-accounting (`h = O(eta^{-2} log M)` at `eta propto eps`, so `2h = O(eps k)` for `k >= K_eps`, absorbing bridge, buffer, and initialization operations in `O(k)`).
- Corrected the open-questions lower bound on `L^*` from `L^* in {4, ..., 8}` to `L^* <= 8`.
- Added exact atom weights `1/4, 1/4, 1/4, 1/4, 1/2, 1/4` to Witness C and stated that its adjacent edges attain `min H_0 = 3/4` exactly.
- Tightened CLI parsing in `checks/verify_clairvoyant_const_cert.py` so invalid `--negative` arguments and unknown flags exit `2` with a usage message.
- Softened the abstract phrasing for the three witnesses (`illustrate the limits of individual steps`), unified page-number references as PDF pages throughout, noted the `pillar_scan.py` root-point rounding artifact near `V_a = 0`, and cleaned internal drafting notes from the archive (`witnessA_profile.py` docstring, `PROOF_NOTES/CLAIMS.md` omitted).
- Reformatted the manuscript on A4 paper with flat archive layout and a single root `SHA256SUMS`.
- Removed intra-filename line-break hints in the LaTeX source and replaced an external Lean filename citation with prose so every filename extracted from the PDF matches a shipped archive file.

## 1.0.0 — December 26, 2026

- Initial release (`https://doi.org/10.5281/zenodo.25672102`).

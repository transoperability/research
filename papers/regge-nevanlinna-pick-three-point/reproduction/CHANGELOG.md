# Changelog

## 1.0.8 (January 2, 2027)

- **Introduction count (must-fix):** Corrected "three exact-rational structural results" to "four exact-rational structural results" to match the four numbered items including Proposition 5.
- **Proof of Proposition 5, endpoint order (must-fix):** Fixed the kernel vector attribution at `d_i = 1` from "the coefficient vectors of `E` and `O`" to "the coefficient vector of `q = E - O` lies in `ker M_ev` when `t = O(x_n)/E(x_n)` (rows `i < n` read `E(x_i) - O(x_i) = q(x_i) = 0` and row `n` reads `tE(x_n) - O(x_n) = 0`) and in `ker M_od` when `t = E(x_n)/O(x_n)` (row `n` reads `E(x_n) - tO(x_n) = 0`)".
- **Corollary 6 (`Any deleted position`) & interval width closed form:** Added Corollary 6 extending Proposition 5 from the leading prefix to any single deleted index `i` (simultaneous row/column permutation, endpoint order determined by the parity of `m_i = #{j != i : x_j < x_i}`), added the closed-form width `U - L = |AD - BC|/|BD|` to Proposition 5, and narrowed Open Question 1 to proper principal submatrices of size at most `n - 2`.
- **Metadata & archive parity:** Updated version to `1.0.8` and date to `January 2, 2027`; omitted the unminted `1.0.8` own-version DOI from PDF page 1, `README.md`, and `CITATION.cff`; moved v1.0.7 (`10.5281/zenodo.25777517`) to previous versions; removed trailing slash on author website URL; recorded v1.0.7 candidate vs. deposited archive hashes in `RUN_RECORD.md`; adjusted geometry margin to `0.78in` (9 pages A4, zero warnings/errors/overfulls) (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).
- **Unchanged verifier:** `evidence/verify_regge_pick.py` (`40180` bytes, SHA-256 `9cc865baa97bfcb30da71ba69fe1230830e7924a8b538d8a8a45211b8cdf16bc`) is unchanged from v1.0.7 (`24/24 ALL_PASS`).

## 1.0.7 (December 30, 2026)

- **Section 5 (new Proposition 5)**: Promoted the general-$n$ parity factorization to a full self-contained proposition and proof: `det P_n = kappa(x) det M_ev det M_od` with `kappa(x) = 2^n / prod_{i,j} (x_i + x_j)` (`> 0` for `x_i > 0`), explicit rational-data hypothesis (with irrational counterexample `n=2, x=(1,sqrt(2)), d_1=1 -> Disc = 17/2 - 6 sqrt(2)`), degenerate-case note (`BD = 0`), and complete Schur-complement proof of the positive-definite leading-prefix interval `[L, U]` (`L < U`), distinct roots, and endpoint order governed by the parity of `m = #{i < n : x_i < x_n}`.
- **Open Questions, item 1**: Updated to `General-n last-value interval (answered)` referencing Proposition 5; what remains open is the analogous endpoint description when only proper principal submatrices other than the leading prefix are controlled.
- **Abstract & Introduction**: Added the interval-width maximum at `r = R` and a one-sentence summary of Proposition 5.
- **Section 2**: Repaired the Veneziano sentence grammar after the zero-intercept qualification.
- **Verifier (`evidence/verify_regge_pick.py` → `1.0.7`)**: Added exact pure-`Fraction` gates `G2G_MINOR_DIFFERENCES_AND_WIDTH_DERIVATIVE` (checking all four `(x,z)`/`(y,z)` minor endpoint-difference identities, `U - L`, the factored derivative `d(U-L)/dr`, width maximum at `r = R`, and `R` monotonicity) and `G5B_PARITY_FACTORIZATION_AND_ENDPOINT_ORDER` (checking Proposition 5 on exact cases for `n = 2..7`, discriminant identity `kappa^2 (AD - BC)^2`, and 8 positive-definite prefix endpoint-order cases covering both parities of `m`). Synchronized verifier version string to `1.0.7`.
- **Section 6**: Expanded verified scope to Sections 2–5 and updated the summary count to `24/24 ALL_PASS`.
- **Package & hash provenance**: Explicitly recorded both the reviewed-candidate and deposited `paper/main.tex` and PDF hash pairs for v1.0.6 in `RUN_RECORD.md`, updated `1.0.6` changelog phrasing, updated date to `December 30, 2026`, removed the trailing slash from the author website URL, moved v1.0.6 (`10.5281/zenodo.25744912`) to previous versions, and omitted the unminted v1.0.7 own-version DOI.
- **Typesetting**: Adjusted margin to `0.83in` for a clean 8-page A4 layout with zero warnings, errors, overfulls, or underfulls; added trailing period on the `Use of AI tools.` heading.

## 1.0.6 (December 29, 2026)

- **Open Questions, item 1**: Resolved the question positively for every `n >= 2` via the parity factorization `det P_n = kappa(x) det M_+ det M_-` (where `(M_+/-)_{ik}` is `x_i^k` or `d_i x_i^k` according to the parity of `k`), showing the discriminant of the quadratic `det P_n(d_n)` is always a rational square without definiteness hypotheses; identifying which roots give the endpoints for general `n` when the prefix is positive definite remains open.
- **Section 2, Veneziano remark**: Qualified the ratio calculation with zero intercept (`where squared mass grows linearly with spin; taking zero intercept, M proportional to sqrt(p)`), since a nonzero intercept shifts the ratio (e.g., `M^2` proportional to `p+1` gives `sqrt(3/2) < 7/5`).
- **Section 2, derivative and threshold monotonicity**: Displayed the explicit factored derivative `d(U-L)/dr` after Corollary 2, and added the exact monotonicity identity `R(x,y,z_2) - R(x,y,z_1) = (y^2-x^2)(z_2-z_1)/[x(y+z_1)(y+z_2)] > 0` for `z_2 > z_1 > y` together with the bounds `(x^2+y^2)/(2xy) < R(x,y,z) < y/x`.
- **Bibliography**: Completed the Fasino–Olshevsky citation (`Structured Matrices in Mathematics, Computer Science, and Engineering I`, Contemporary Mathematics **280**, AMS, 2001, pp. 301–312).
- **Package & hash provenance**: Regenerated `RUN_RECORD.md` programmatically from the reviewed candidate `paper/main.tex` and PDF bytes (the deposited files additionally carry the minted DOI line; both digest pairs are listed in `RUN_RECORD.md` and `SHA256SUMS`), and corrected the historical record for v1.0.5 (the deposited v1.0.5 archive had `paper/regge_nevanlinna_pick_three_point_1.0.5.pdf` at `97358` bytes / `97e4de29bd99465fc59cc94cea82a5ccba49a1b51e9e311c589b5c29161566ee` and `paper/main.tex` at `24140` bytes / `be0f5c53addac5408181e852e7c32e8b4a291ab33810032bcf30faacd73d8259`, with own-version DOI `10.5281/zenodo.25702449` printed on page 1; the earlier `RUN_RECORD.md` entries `373274` / `a886595d...` and `23766` / `354adbd8...` referred to the pre-release candidate).
- **Metadata**: Updated version to `1.0.6` and date to `December 29, 2026`, removed the trailing slash from the author website URL, moved v1.0.5 (`10.5281/zenodo.25702449`) to previous versions, and omitted the unminted v1.0.6 own-version DOI. `evidence/verify_regge_pick.py` is unchanged.

## 1.0.5 (December 28, 2026)

- Fixed typo in the first display of the Proof of Theorem 1: changed the second numerator factor from `(bx-ay)` to `(by-ax)`.
- Added the exact interval-width maximum observation after Corollary 2: `U - L` is maximized uniquely at `r = R` with value `a(z-x)(z+x)(z-y)/[xz(y+z)]`.
- Updated the general-`n` Open Question with the independent exact check count (819 random rational node/prefix choices, `n = 2..7` including signed prefix values, all with exact rational square discriminants).
- Synchronized `RUN_RECORD.md` programmatically with the deposited `paper/main.tex` and PDF digests, marked v1.0.3 as an unpublished candidate folded into 1.0.4, updated version to `1.0.5` and date to `December 28, 2026`, moved v1.0.4 (`10.5281/zenodo.25688440`) to previous versions, and omitted the unminted v1.0.5 own-version DOI.

## 1.0.4 (December 27, 2026)

- Shortened title to `Three-Point Nevanlinna–Pick Bounds for Regge Trajectories` (keeping the Concept DOI `10.5281/zenodo.25613896`; the shift-hierarchy independence and four-node obstruction results remain in the abstract and Sections 3--4).
- Added verified Crossref DOI `doi:10.1007/bf02824451` to the Veneziano (1968) reference.
- All mathematical content, proofs, figures, and `evidence/verify_regge_pick.py` are unchanged from version 1.0.3.

## 1.0.3 (December 27, 2026; unpublished candidate, folded into 1.0.4)

- Post-release review revision of version 1.0.2 (`doi:10.5281/zenodo.25683364`).
- Clarified the example following Corollary 2: at nodes `(1/2, 3/2, 5/2)`, the admissible ratio range is `[1/3, 3]`, so `R(1/2, 3/2, 5/2) = 2` lies inside the admissible range rather than at an endpoint, and non-flattening holds for every `r` in `(2, 3]`.
- Removed the internal script-process sentence in Section 5 and narrowed Section 5's opening sentence to state that the verifier checks printed identities, interval endpoints, witnesses, and minor signs in Sections 2--4.
- Removed the trailing slash from the author website link, omitted the unminted own-version DOI while recording version 1.0.2 (`doi:10.5281/zenodo.25683364`) under previous versions, and updated `RUN_RECORD.md` with freshly compiled PDF/TeX digests.

## 1.0.2 (December 27, 2026)

- Clarified shift-family scope in the Abstract and Section 3: `q = 1` (`3x3`, spins `2,3,4`) lies inside the range `J(0) < q < min_a p_a` derived by Banerjee et al., whereas `q = 0` (`M_0(0) = 0`) is an abstract extension outside `J(0) < q` for `J(0) ~ 0.5`. Highlighted that the four boundary inequalities factor into positive terms and that Witness C shows the in-family `q = 1` condition alone does not imply increment concavity.
- Added the explicit derivation of `I_{q=0} = [2661/1244, 377/163]` in Section 3: `det P^{(q=0)}(M_4)` is quadratic in `M_4` with negative leading coefficient `-50693/5292000000` and roots `2661/1244` and `377/163`, and the leading `3x3` minor on `(1,2,3)` is the positive constant `1007/4320000`.
- Refined Figure 1 so Witness A, B, and C labels all sit below the `M_4` axis, added a note on Pick's 1916 publication vs. 1915 citation, noted boundary non-flattening for `R(1/2,3/2,5/2) = 2`, clarified exploratory PDG gates `G4A`–`G4C` in `README.md`, and thanked Banerjee et al. for stating the `q` range explicitly.
- Switched manuscript typesetting to A4 (`T1`/`lmodern`), standardized cover date (`December 27, 2026`), four-line `.com`-only author block (ORCID line above `www.transoperability.com`, no trailing slash), topic-first plus house keywords, and omitted unminted own-version DOI entries while retaining Concept DOI `10.5281/zenodo.25613896` and previous version DOIs.
- Updated `RUN_RECORD.md` with freshly verified PDF/TeX/verifier digests and switched the archive to a flat root layout with root-relative `SHA256SUMS`.

## 1.0.1 (25 December 2026)

- Fixed the printed prefactor in `eq:det3fac` (Theorem 1) by removing the extraneous Vandermonde square factor `(x-y)^2 (y-z)^2 (z-x)^2` and deleted the accompanying normalization-factor sentence. Added verifier gate `G2F_PRINTED_DET3_FACTORIZATION` checking the exact printed formula (including `(2,3,5;2,4,8) -> 27/24500`).
- Added a complete algebraic proof of Theorem 1 (with exact factorizations for `U - L` and all four `(x,z)` / `(y,z)` minor endpoint inequalities), removed the unarchived companion-test reference, and added the proof of `R in (1, y/x)` in Corollary 2.
- Added a boundary rank-drop paragraph at the end of Section 2.
- Specified all inputs, shift conventions (`M_0(0)=0`, `M_0(1)=M_1=1`), increment-concavity definition (`M_4 <= 23/10`), and proper `3x3` submatrix intervals before Theorem 3, and added a vector TikZ diagram (Figure 1) illustrating the crossing of `I_{q=0}` and `I_{q=1}`.
- Corrected the Veneziano integer-shift sample description (`p in {1,4,9,16,25}`, `M_p = sqrt(p)`) and explicitly defined the non-analytic kink test (`d=(1,2,5/2,3)` on `x=(1,2,3,4)`).
- Expanded the bibliography with Pick (1916), Nevanlinna (1919), Fasino--Olshevsky, Veneziano (1968), and Berman--Riva (`arXiv:2612.07430`), clarified scope (no new mass bound; abstract sequences), and tightened origin-inclusive strict concavity in Proposition 4.
- Updated `evidence/verify_regge_pick.py` to version `1.0.1`: documented exploratory gates (`G1`, `G2E`, `G4A`--`G4C`), removed the unused seal constant, switched `--mutate 3` and `--mutate 4` to input mutations, and expanded `--negative` to four deliberate false claims.

## 1.0.0 (23 December 2026)

- Initial release.

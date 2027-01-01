## Version 1.0.7 (January 1, 2027)

- **Open Question 3 (effective half-slope law):** Scoped the explicit bound `M = 5` in Theorem 5 to `delta <= -5` for all sufficiently large `c`, stating that an explicit remainder bound bridging `20 <= c <= 160` and the asymptotic regime remains open.
- **Theorem 5 proof (`n >= M` explicit threshold):** Inserted the exact sufficient threshold `M = 7514` (`1/27 > 0`, vs. `-13/81 < 0` at `M = 7513`), explicitly distinguished from `M = 5` in the `m*(c)` paragraph, leaving only `12 <= n <= 7513`, `2 <= d <= 39` to the limit argument.
- **Open Question 1 & `verify_h134.py` (9/9 checks):** Added pure-integer outward-rounded interval sign certification (scale `10^40`) for `(n, d) = (11, 39)` at `m = 7254` (`V > 0`) and `m = 7255` (`V < 0`), plus exact rational checks of `M = 7514`/`7513`; noted that `m_0` still requires a persistence argument for all larger `m`.
- **Bibliography:** Removed the unavailable unpublished manuscript entry `jung2026h132` (all ranges `6 <= m <= 26` are directly verified by `verify_h134.py`).
- **Lineage & metadata:** Added `v1.0.2` (`10.5281/zenodo.25787036`) and `v1.0.6` (`10.5281/zenodo.25818171`) across `README.md`, `CITATION.cff`, and `RUN_RECORD.txt`; aligned `pdfkeywords` order with `CITATION.cff`; removed unminted top-level `doi:` from `CITATION.cff`; added `Key idea` box on page 1 (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

# Changelog

## 1.0.6 — December 31, 2026

Proof strengthening and lineage correction following post-release review of v1.0.5 (`10.5281/zenodo.25808490`). The verification script `verify_h134.py` and figure `fig1_h134.png` are bit-identical to v1.0.5.

- **Explicit closed form and constants in Theorem 5 proof:** Inserted the rational closed form $g_1(x) = \frac{2(2x^5+10x^4+20x^3+22x^2+5x+1)}{(1+x)^5}$ with $g_1'(x) = \frac{12x(4+3x-x^2)}{(1+x)^7} > 0$ on $(0,3/4]$, yielding $\sup_{[0,1/2]} g_1 = 260/81$, $\sup_{[0,3/4]} g_1 = 59804/16807$, and the explicit threshold $M=5$ ($\frac{81}{64}\cdot\frac{59804}{16807} = \frac{1211031}{268912} \approx 4.5034 < 5$). Set explicit constants $C_1 = 260/81$ and $C_2 = 1482 + 1 = 1483$ (from $\sup_{2\le d\le 39,\,0\le x\le 1/2}|P_d(x)| = P_{39}(0) = 1482$ plus $1$ for the uniform $O(c^{-1})$ remainders).
- **Closed $n \ge M$ remainder absorption:** Stated explicitly that $C_1$ and $\sup|P_d|$ are fixed first, adding $1$ to $C_2$ absorbs the uniform $O(c^{-1})$ remainders, and since $(c-d)/c \to 1$ uniformly in $n$ as $m \to \infty$, choosing $M$ with $\frac{1}{2}(\frac{32}{81}(M+2)-C_1)-C_2 > 0$ yields positivity for every $n \ge M$ and all large $m$.
- **Open Questions 1 & 3 precision:** Clarified that at $m=6400$ one has $V>0$ for $n=11$ and every $2 \le d \le 39$ (at $(11,39)$, $c^2V \approx 0.0195$), while $V \le 0$ for some $d$ at $n=10$; added the 100-digit sign-change bracket between $m=7254$ ($c^2V \approx +6.40 \times 10^{-6}$) and $m=7255$ ($c^2V \approx -1.38 \times 10^{-5}$) pending exact-rational certification, and noted in Open Question 3 that $\delta \le -5$ is closed by $M=5$.
- **Lineage and metadata cleanup:** Corrected version lineage across `main.tex`, `README.md`, `CITATION.cff`, and `RUN_RECORD.txt` to prior version v1.0.5 (`10.5281/zenodo.25808490`) with earlier versions v1.0.4 (`10.5281/zenodo.25803071`) and v1.0.3 (`10.5281/zenodo.25792969`); aligned `README.md` date to December 31, 2026; updated `RUN_RECORD.txt` title to the current 12-word title; removed trailing slash from author URL and Page 1 record banner; kept `CITATION.cff` without an unminted top-level `doi:` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.5 — December 31, 2026

Metadata and bibliography update (mathematics, theorems, figure, and verification script `verify_h134.py` are bit-identical to v1.0.4).

- Shortened title to 12 words (under 14 words, no list joins) while keeping concept DOI `10.5281/zenodo.25464255`: *Forward-Difference Breakdown and Half-Slope Law for Blow-Up Defect Ratios*.
- Updated `pdftitle` in `main.tex` and `title`/`version` in `CITATION.cff` to match verbatim.
- Added `doi:10.1007/bf02592679` to Bernstein (1928), *Sur les fonctions absolument monotones*.

## Version 1.0.4 (December 31, 2026)

- **Completed Theorem 5 proof (uniformity, tails, and constants):** Added explicit uniformity justification for $j \le c^{1/3}$ (including $x \to 0$ and $j > m$), explicit tail bounds for $j > c^{1/3}$ uniformly in $x \in [0,3/4]$, explicit binomial-series derivation of $P_d(x)$, explicit threshold $M > \frac{81}{64}\sup_{[0,3/4]}|g_1|$ for $\delta \le -M$, explicit finiteness argument for bounded $(n,d)$ pairs, and explicit origin of $C_1, C_2$ for $n \ge M$.
- **Corollary 6 monotonicity:** Added the exact difference identity $\kappa(d+1)-\kappa(d)=\frac{1}{2}-\frac{27}{32}(d+1)(2/3)^{d+2}(4-d)\ge\frac{1}{2}$ for $d\ge4$, showing the maximum is attained at the right endpoint $D$ for every $D\ge5$ and at $\kappa(2)=-10.125$ for $D\in\{2,3,4\}$.
- **Verification scope statement:** Restricted the opening sentence of Section 5 to finite-range results and exact constants $g_1(1/2), \kappa(39), \kappa(49), \kappa(80)$, clarifying that the asymptotic statements are proved analytically in Section 4.
- **Open Question 1 lower bound:** Recorded the bottleneck $(n,d)=(11,39)$ limit $\approx -0.148$, next-order coefficient $\approx 2170.6$ in $1/c$, and $m_0 > 6400$ ($c^2V \approx 0.0195 > 0$ at $m=6400$).
- **Metadata:** Updated cover line to Version 1.0.4 (prior version v1.0.3: `10.5281/zenodo.25792969`), bumped `CITATION.cff` and `README.md` to `1.0.4`.


## 1.0.3 — December 30, 2026

- Corrected the citation DOI for the eight-plateau audit from `10.5281/zenodo.25764896` to `10.5281/zenodo.25564896` (and updated the bibliography title to *The Eight-Plateau Breakdown Staircase and Refutation of the Length-11 Trigger Law for Blow-Up Defect Ratios*) across `main.tex`, `README.md`, `CITATION.cff`, and `CHANGELOG.md` following post-release review.
- Removed all references to the unrelated concept DOI `10.5281/zenodo.24763403` (in the Introduction, bibliography, and `README.md`), updated `\bibitem{jung2026h133}` to its published DOI `10.5281/zenodo.25509107`, and marked `\bibitem{jung2026h132}` as `unpublished manuscript`.
- Added version `1.0.3`, concept DOI `10.5281/zenodo.25464255`, and prior version v1.0.2 (`10.5281/zenodo.25787036`) to the cover date line; removed the trailing slash on `https://www.transoperability.com` and the Page 1 banner line.
- Added **Theorem 5 (`Eventual frontier`)** proving that for the fixed window `c in [k+2, k+39]`, `k_max(m) = 2m + 11` with `S(m, 2m+11) = {2m+50}` for all sufficiently large `m` and `m*(c) = floor(c/2) + 5` for all sufficiently large `c`, together with **Corollary 6 (`Arbitrary fixed window`)** giving `k_max,D(m) = 2m + floor(max_{2<=d<=D} kappa(d))` (including `D = 49 -> 2m + 16` and `D = 80 -> 2m + 31`). Updated Open Questions 1–3 accordingly and added Open Question 4 (unbounded window).
- Extended full all-order exact-rational verification of Proposition 4 (`m*(c) = floor(c/2) + 5`) from `20 <= c <= 100` (81 consecutive integers) to `20 <= c <= 160` (141 consecutive integers) in both `main.tex` and `verify_h134.py`.
- Added direct verification of the widened band `c in [k_max(m)+40, k_max(m)+80]` at each `k_max(m)` and exact-rational verification of `g_1(1/2) = 260/81` and `kappa(d)` thresholds (`D = 39, 49, 80`) in `verify_h134.py` (`8/8` checks); aligned text to state the `k_max(m)` scope honestly.
- Fixed the duplicated phrase in the proof of Lemma 3 (`lem:tail`), softened `"universal sawtooth signature"` in Theorem 2 to `"following sawtooth profile on this range"`, updated Open Question 2 to `"Among the jumps computed so far"`, listed `sys` in §Verification imports, and added `RUN_RECORD.txt`.
- Reordered `pdfkeywords` so `B2AGI, Transoperability, Theory of Transoperability, ToT` come first, matching `CITATION.cff` exactly; moved `10.5281/zenodo.25787036` into `CITATION.cff` `identifiers:` with no unminted top-level `doi:`.

## 1.0.2 — December 30, 2026

- Published version `10.5281/zenodo.25787036` (superseding v1.0.1 `10.5281/zenodo.25484432`). Demoted the `"Length-11 trigger"` framing to a finite-range profile on `6 <= m <= 26`, clarified Hausdorff–Bernstein–Widder attribution, completed two omitted steps in Lemma 3 (`lem:tail`), added CLI negative controls (`--negative`, unknown-flag exit `2`), and corrected Concept DOI metadata.

## 1.0.1 — December 21, 2026

- Published version `10.5281/zenodo.25484432` (superseding v1.0.0 `10.5281/zenodo.25464256`).

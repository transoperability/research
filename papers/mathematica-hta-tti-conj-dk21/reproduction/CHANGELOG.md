## 1.0.10 (2027-01-01)
- Reconciled the `1.0.9` changelog entry with the actual published v1.0.9 package (page-1 DOI banner, raw URL macro, trailing slash, and `CITATION.cff` top-level `doi:`).
- Updated Open Questions (1) to replace the refuted question about the gap `n - 6` persisting for all `k >= 3, n >= 2k` with the spider counterexample (legs `floor((n-1)/2)`, `floor((n-2)/2)`, `1` give gap `2` or `3` for `k = 3, n >= 10`, and `110 < 112` for `k = 21, n = 118`).
- Added the independently verified threshold `n_0(25) = 85` (`lambda(83) = 1288`, `lambda(84) = 1290 < 1300 = lambda(85) = lambda(86) = lambda(87) = L(P_n)`) and the extended `j = ceil(k/2) + 1` closed-form gap observations on `3 <= k <= 81, 2k <= n <= 300` (`17,143` pairs, `40` coincidences at odd `k, n = 2k + 4`) to Open Questions (1).
- Replaced the `assert` in `verification/verify_witness.py` with an explicit `if ... raise SystemExit(1)` check so Python `-O` also enforces the coincidence-location condition, and added an explicit `n = 52` minimum-margin assertion (`22` at `(7, 7, 7)`) in `verification/verify_hta_dk21.py`.
- Updated `paper/main.tex` date to `January 1, 2027`, removed the raw URL macro and trailing slash on `www.transoperability.com`, labeled the v1.0.9 DOI as base record, and updated lineage to `Previous version (v1.0.9): 10.5281/zenodo.25734206`.

## 1.0.9 (2026-12-29)
- Reconciled `CHANGELOG.md` entry for v1.0.8 with the published v1.0.8 archive (`10.5281/zenodo.25729706`) and explicitly recorded that version 1.0.7 was not published.
- Synchronized `README.md` PDF page count with the compiled A4 PDF and clarified per-script runtime estimates (`verify_hta_dk21.py` vs. `verify_n0_table.py` vs. `verify_witness.py`).
- Added the exact coincidence-location assertion `assert k % 2 == 1 and n == 2 * k + 4, (k, n)` in `verification/verify_witness.py` for the 20 odd-`k` pairs outside `j = ceil(k/2)`.
- Updated page 1 of `paper/main.tex` to list `Previous version (v1.0.8): 10.5281/zenodo.25729706` and retained the own-version DOI banner (`doi:10.5281/zenodo.25734206`), raw URL macro, and trailing slash on `www.transoperability.com`; `CITATION.cff` retained top-level `doi: "10.5281/zenodo.25734206"` alongside `identifiers:` (corrected from an earlier draft note during post-release review).

## 1.0.8 (2026-12-29)
- Version 1.0.7 was not published; version 1.0.8 followed 1.0.6 directly.
- Corrected Open Questions (1) `W_n` count from `999,994` (`k >= 1`) to `996,004` (`3 <= k <= floor(n/2)`, `6 <= n <= 2000`) and added `verification/verify_witness.py` (with `--negative` and fail-closed CLI).
- Extended `n_0(k)` table and `verification/verify_n0_table.py` to `k = 24` (`n_0(24) = 80`, token `N0_TABLE_PASS k=2..24`), and added `--negative` NEGATIVE_CONTROL.
- Specified the exact computed `(k, n)` range for the leaf-at-`j` boundary formula (`3 <= k <= 41`, `2k <= n <= 200`, `57,860` cases; fails at `j = ceil(k/2) + 1` for `6,103` of `6,123` pairs, coinciding only at odd `k` with `n = 2k + 4`).
- Updated `Previous version (1.0.6): 10.5281/zenodo.25722001` on page 1 of `paper/main.tex` and in `README.md`, and set the top-level `doi:` in `CITATION.cff` to `10.5281/zenodo.25729706`.

## Version 1.0.6 (2026-12-28)
- Fixed a proof-step gap in Lemma `lem:upper` identified during post-release review: changed the positivity check point from `N = (61 - 1)/2 = 30` to `N = (52 - 1)/2 = 51/2` (where every value and derivative across all 781 partitions is positive by exact rational arithmetic, with smallest margin `22` at `(7,7,7)` for `n = 52` and `979/4` at `(10,10,1)` for `n = 61`), explicitly stating convexity of the quadratic in `N`.
- Bundled `verification/verify_n0_table.py` (calling `min_lower`, `exact_gap`, and `path_weights` from `verification/verify_hta_dk21.py`, zero external dependencies) to certify `n_0(k)` and non-path gaps `n - 6` for `2 <= k <= 23` (`N0_TABLE_PASS k=2..23`), documenting its run command in `README.md` and Remark `Verification and scope`.
- Extended Open Questions (1) to `k = 23` (`n_0(23) = 73`), added the two-sentence parity stabilization proof explaining why checking `n_0 - 1`, `n_0`, and `n_0 + 1` certifies `n_0(k)`, and added the full-range `W_n` witness / leaf-boundary (`2 <= j <= ceil(k/2)`) question.
- Appended the closing zeros `0, 0` at `n = 61, 62` to the Open Questions (3) deficit sequence.
- Updated version lineage in `paper/main.tex` and `README.md` (previous version v1.0.5 = `10.5281/zenodo.25711675`) and bumped `CITATION.cff` to `1.0.6`.
- `verification/verify_hta_dk21.py` and `expected.txt` are unchanged from v1.0.5.

## Version 1.0.5 (2026-12-28)
- Synchronized full previous-version DOI lineage in `paper/main.tex` and `README.md` (previous version v1.0.4 = `10.5281/zenodo.25704583`; prior versions v1.0.3 = `10.5281/zenodo.25702581`, v1.0.2 = `10.5281/zenodo.25701377`, v1.0.1 = `10.5281/zenodo.25700381`), added companion `k=26` link (`10.5281/zenodo.25639675`), bumped `CITATION.cff` to `1.0.5`, and updated `README.md` runtime estimate.
- Strengthened Lemma `lem:upper` from `n >= 61` to `n >= 52`, recording exact minimum margin `1078/49 = 22` at `(7,7,7)` for `n = 52` and failure at `(7,7,6,1)` for `n = 51`.
- Updated Open Questions (1) and (3) with exact independently verified recursion results (`14 <= k <= 22` have `n_0(k) = 30, 33, 38, 41, 46, 51, 56, 61, 68` and gap `n - 6` on `2k <= n <= n_0(k) - 1`; `2 <= k <= 13` have empty range `n_0(k) = 2k`) and the exact `k = 21` deficit table on `42 <= n <= 60` (highlighting the non-monotone tail `lambda(59) = 763 > lambda(60) = 762`).
- `verification/verify_hta_dk21.py` and `expected.txt` are unchanged from v1.0.4.

# Changelog

## 1.0.4 — 2026-12-28
- Refined the Abstract attribution sentence so the $k=21$ inequality and equality case ($n\ge 42$) are clearly scoped as an independent centroid-branch proof of Schubr's recorded result, and the quantitative addition is specified as the partial-sum separation threshold ($n\ge 61$) and the exact non-path gap ($n-6$ for $42\le n\le 60$).
- No mathematical statements, proofs, tables, or verification scripts changed relative to 1.0.3.

## 1.0.3 — 2026-12-28
- Corrected attribution of the general-k equality characterization following editorial review: clarified in the Abstract, Introduction, and Acknowledgments that Schubr (doi:10.5281/zenodo.25313218) attributes proofs of the inequality to Xie, TrureTuring, and He, gives a further derivation, and determines the equality cases.
- Defined n_0(k) explicitly in Open Questions item (1) as the least order from which the minimum lower sum is at least that of the path for every larger order, restricting the question to nonempty ranges 2k <= n <= n_0(k) - 1.
- Updated front-matter version links to Previous version 1.0.2 (10.5281/zenodo.25701377) and Prior version 1.0.1 (10.5281/zenodo.25700381).

## 1.0.2 — 2026-12-28
- Clarified the Abstract sentence on the n >= 61 separation threshold following editorial review: specified that the two halves of the gap separate once every transmission is measured from that of a centroid c (that is, for t(v) - t(c)), comparing the sums of the 21 smallest and 21 largest of these shifted numbers.
- Converted page layout to A4 (5 pp.), added a framed `Key idea.` box after the Abstract, aligned visible and PDF keywords with `CITATION.cff`, standardized the AI disclosure wording, and refreshed front-matter version links to Concept DOI 10.5281/zenodo.25639578 with previous versions 1.0.1 (10.5281/zenodo.25700381) and 1.0.0 (10.5281/zenodo.25639579).
- Removed the trailing slash on `www.transoperability.com`, removed the retired secondary domain URL from `README.md`, and removed the stale `1.0.1` DOI line from `CITATION.cff`.

## 1.0.1 — 2026-12-26
- Attribution update (prior general-k resolution): cited S. Schubr (doi:10.5281/zenodo.25313218, 16 December 2026) in Abstract, Introduction, Acknowledgments, and Bibliography, noting that the general-k inequality and equality characterization are recorded there (attributing proofs to Xie, TrureTuring, and He).
- Expanded three compressed proof steps: tie-breaking and disjointness of Q and A; intermediate leaf-deletion inequalities lambda(n) <= L(T') <= sum_Q w_{T'} <= L(T) = lambda(n+2); and equating the DP maximum over disjoint pairs with D_k(T).
- Added extremal non-path witness (P_{n-1} with a leaf attached to its second vertex attains gap n-6 for 42 <= n <= 60), upper-sum separation note (n = 52 vs. lower-sum bottleneck n = 61), lambda(60) = 762 sharpness value, and minimum allocation margin 979/4 at partition (10,10,1).
- Added Acknowledgments and Open Questions (Settled, Open, Decisive step, Start here); cleaned PDF/printed/CITATION keywords; added Concept DOI and the secondary website URL alongside www.transoperability.com on page 1.
- Updated `verification/verify_hta_dk21.py` with `flush=True`, `--negative` negative control (exit 1), unknown-argument rejection (exit 2), and checks for lambda(60)=762, upper threshold n=52, margin 979/4, and the extremal witness.

## 1.0.0 — 2026-12-26
- Initial release (doi:10.5281/zenodo.25639579).
- Following post-release review, extended Open Questions (1), Remark 6, and verification/verify_n0_table.py from k=2..24 to k=2..25 (n_0(25)=85 certified by lambda(83)=1288, lambda(84)=1290 < 1300 = lambda(85)=lambda(86)=lambda(87), and exact non-path gap n-6 verified for all 35 orders 50 <= n <= 84; question remains open for k >= 26).

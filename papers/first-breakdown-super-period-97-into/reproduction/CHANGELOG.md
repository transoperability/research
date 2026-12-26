# Changelog

## 1.0.3 (2026-12-25)

Revisions following post-release review of v1.0.2 (`doi:10.5281/zenodo.25614521`; Concept DOI `doi:10.5281/zenodo.25536533`):

- **Whiplash scope & threshold (Abstract, Theorem 3, README)**: Scoped the `+8` reset whiplash (`3 -> 11`) to the certified range `1 <= o <= 31` (removed `"all-time"`). In Theorem 3, explicitly defined whiplash jumps by `Delta L_res(o) >= 6` at `(o=16,20,24,29)` with `(+6,+6,+7,+8)`, noting the remaining positive tail jumps `+3` at `o=9` and `+2` at `o=12`.
- **Abstract precision**: Replaced `(incrementing by +24)` with `(the distinct block lengths 73, 97, 121 differing by +24)`, and replaced `across all 534 orders 131 <= m <= 664` with `across the 22 tail plateaus 9 <= o <= 30 spanning 534 orders 131 <= m <= 664`.
- **Observation block-end indexing**: Corrected the phrasing to distinguish block-final values at `o=11,15,19,23,28` (`5,5,5,7,6`) from the succeeding head resets at `o=12,16,20,24,29` (`4,1,2,4,3`).
- **Front-matter & metadata accuracy (erratum to v1.0.2 CHANGELOG)**: Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on Page 1 of `main.tex` (v1.0.2 omitted `.org` despite its changelog claiming both were present). Set `CITATION.cff` `doi` to placeholder `"10.5281/zenodo.25623282"` and `version` to `"1.0.3"` (v1.0.2 carried `"10.5281/zenodo.25614521"` rather than a placeholder). Updated header banner to `Concept DOI: 10.5281/zenodo.25536533` and `Previous version (v1.0.2): 10.5281/zenodo.25614521`.
- **Hausdorff scope & Theorem 1 search range**: Narrowed the Hausdorff remark in Section 1 to a single starting-point inequality at `a=2` for each fixed `(k,c)` (no complete-monotonicity or moment-representation claim). Stated the scan bounds (`k+1` within `45` and `k+2` within `10` of each window midpoint; `k >= k^*+3` and `c` far from the window not excluded) directly inside Theorem 1.
- **Negative test flag (`verify_h142.py`)**: Added `--negative` (flips `c_max` at `m=665` from `1493` to `1494`, producing `bad=1` and exit status `1`). Re-ran `verify_h142.py` in `-I -S -B`, `-I -B -O`, and `--negative`. `verify_allorders_h142.py` and `fig1_h142.png` remain byte-identical to v1.0.2 and were not re-executed.

## 1.0.2 (2026-12-23)

Revisions following post-release review of v1.0.1 (`doi:10.5281/zenodo.25557354`; Concept DOI `doi:10.5281/zenodo.25536533`):

- **Search-range qualification (Abstract, Section 1, Theorem 1)**: Explicitly scoped `k^*(m) = 2m - 10 + o(m)` as the largest admissible index found in the search range of Theorem 1 (`k+1` within `45` and `k+2` within `10` of each window midpoint; `k >= k^*+3` and `c` far from the window are not excluded here).
- **References & external anchor**: Added series concept DOI `10.5281/zenodo.24763403`, concept DOI `10.5281/zenodo.25535716` for H139, and classical anchor F. Hausdorff (1921), *Summationsmethoden und Momentfolgen I, II*, Math. Z. 9, 74–109; 280–299, with a sentence in Section 1 connecting the sign condition to Hausdorff complete monotonicity.
- **Domain & wording polish**: Narrowed the definition domain of `W(d,a)` to `d, a >= 2`; replaced `"crossing 60"` with `"reaching 60"`; softened the Observation wording to `"consistent with the block lengthening"`.
- **Metadata hygiene**: Replaced `pdfkeywords` with mathematical keywords; aligned Page 1 (`Version 1.0.2, 23 December 2026 (post-release review of v1.0.1)`, both `transoperability.com` and `transoperability.org`, `Previous version (v1.0.1): doi:10.5281/zenodo.25557354`) and `CITATION.cff` (`version: "1.0.2"`, `type: article`, placeholder `doi: "10.5281/zenodo.25614521"`, omitted `date-released`).
- **Unchanged**: Both verification scripts (`verify_h142.py`, `verify_allorders_h142.py`) and `fig1_h142.png` remain byte-identical to v1.0.1.

# Changelog

## Version 1.0.1

Revision addressing items from post-release review of version 1.0.0 (`doi:10.5281/zenodo.25536534`; Concept DOI `doi:10.5281/zenodo.25536533`):

1. **All-orders verification and scope qualification (Abstract, Theorem 1, Proof, Table 2):** Added `verify_allorders_h142.py`, a pure standard-library certified-integer interval-arithmetic verifier (precision `2^1500` with exact binary-splitting `Fraction` fallback; zero floating-point operations, zero `assert` statements, zero file writes) covering all 660 consecutive orders `6 <= m <= 665`. At `k = 2m - 10 + o(m)` it scans `c in [max(c_min_dom, c_lo_ref(m) - 12), c_hi_ref(m) + 12]` (`c_min_dom = k + 2` at `m = 6`, `k + 3` for `m >= 7`), verifying one contiguous non-positive window strictly inside the bounds and matching all 63 printed windows. It also checks `A(m, k + 1, c) > 0` for `c >= k + 4` within 45 of the window midpoint and `A(m, k + 2, c) > 0` for `c >= k + 5` within 10 (`100,191` evaluations, `0` fallbacks, `SUMMARY: 3/3 checks PASSED`, byte-identical under `-I -S -B` and `-I -B -O`). Qualified maximality claims as holding within the stated search range, updated Table 2 scopes for checks 1–3 (`31 jump pairs`, `31 jump pairs and m = 6`, `arithmetic on 31 tabulated jump pairs`), and added a row for `verify_allorders_h142.py`.
2. **Notation and observation refinements:** Explicitly defined `g_c(a) := W(c+1,a)/W(c,a)` and `f_{c-k,c}(a) := W(c-k,a)/W(c,a)` in Section 1. Replaced Corollary 1 with `Observation (o <= 30)` including the first block end `o = 11 -> 12` (`5 -> 4`).
3. **Metadata and front matter:** Updated Page 1 author block to include both `https://www.transoperability.com/` and `https://www.transoperability.org/`, added explicit `Concept DOI: 10.5281/zenodo.25536533` and `Previous version (v1.0.0): 10.5281/zenodo.25536534` labels, and updated `CITATION.cff` (`version: "1.0.1"`, `type: article`, placeholder DOI `10.5281/zenodo.25614521`, `date-released` omitted).

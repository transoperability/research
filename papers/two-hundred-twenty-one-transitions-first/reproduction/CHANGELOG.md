# Changelog

## 1.0.3 (2026-12-24)

Revision following post-release review of version 1.0.2 (`doi:10.5281/zenodo.25589061`; Concept DOI `10.5281/zenodo.25520237`; series concept DOI `10.5281/zenodo.24763403`; verifier `verify_h169.py` unchanged from v1.0.2):

- **Conjecture 4 (`main.tex`)**: Restated Conjecture 4 with `m_0 = 6` over all integers `6 <= m <= 5262` and `o = #{j >= 1 : m_j <= m}` so that it covers maximality, the `o = 0` plateau (`m = 7, 8, 9`), and jump orders consistently with the Abstract and Section 1.
- **Table 1 header (`main.tex`)**: Changed the last column header from `Delta L_res / milestone` to `Delta L_res(o-1) / milestone` to match the backward differences printed in each row against Theorem 3's forward-difference definition `Delta L_res(o) = L_res(o+1) - L_res(o)`.
- **Theorem 1 data pointer (`main.tex`)**: Pointed `o = 1,...,211` explicitly to the `TRANSITIONS` table of `verify_h169.py` in the companion archive.
- **Header & metadata hygiene**: Added `https://www.transoperability.org/` to Page 1, bumped version to `1.0.3`, listed previous `v1.0.2`, `v1.0.1`, and `v1.0.0` DOIs, removed the standalone `v1.0.2` DOI banner below the title block, cleaned `pdfkeywords`, set `CITATION.cff` placeholder DOI (`10.5281/zenodo.25606614`), and regenerated `main.pdf` and `SHA256SUMS`.

## 1.0.2 (2026-12-24)

Revision following post-release review of version 1.0.1 (`doi:10.5281/zenodo.25584496`; Concept DOI `10.5281/zenodo.25520237`; series concept DOI `10.5281/zenodo.24763403`):

- **Scope narrowing (Abstract & Open Questions #1):** Clarified that the script certifies 221 exact jump transition pairs across `6 <= m <= 5262` (exhaustive interior signs in all 442 jump-pair windows, 28,577 signs including outer brackets, and sampled next-gap clearance at 3 points per window); maximality outside those points and 222-plateau behaviour at intermediate non-jump orders are separated as Conjecture 4.
- **DOI labeling, citations & prose:** Corrected the paper Concept DOI label on Page 1 and `README.md` to `10.5281/zenodo.25520237` (distinguishing series concept DOI `10.5281/zenodo.24763403`, previous version 1.0.1 `10.5281/zenodo.25584496`, and v1.0.0 `10.5281/zenodo.25520238`). Added Hausdorff (1921) references (`doi:10.1007/BF01378337`, `doi:10.1007/BF01279032`), qualified `S(m,k,c)` as an `a = 2` shadow of complete monotonicity in Section 1, replaced the `o = 205` phrasing (`reaching L_res = 33 at o = 205 while skipping 32`), and qualified `"all-time"` wording in the Abstract with `"(through o = 221)"`.
- **Verifier (`verify_h169.py`):** Updated the docstring scope note to match the exhaustive Check 1 loop, made CLI argument parsing strict (unknown flags print usage and exit `2`), and added `--negative` mutating the last reset window upper bound `11812 -> 11813` (exits `1`). Recorded the exact executed scope (Checks 3–5, `--o-range 1 40` in `-I -B` and `-I -B -O`, and `--negative`) honestly in Section 4 and `README.md`.
- **Metadata & license:** Added `lmodern`, cleaned `pdfkeywords` to mathematical terms, aligned license to `CC-BY-4.0` in `CITATION.cff` and `README.md`, and distinguished the revision date (`2026-12-24`) from the prior release date (`2026-12-22`).

## 1.0.1 (2026-12-22)

Revision following post-release review of version 1.0.0 (`doi:10.5281/zenodo.25520238`):

- Narrowed the contiguous window statement in Section 1 and upgraded `verify_h169.py` Check 1 to an exhaustive scan across all 442 jump-pair windows (28,577 signs total) with `--o-range` slicing.
- Added explicit 42-element `block_lens` equality check in Check 4.

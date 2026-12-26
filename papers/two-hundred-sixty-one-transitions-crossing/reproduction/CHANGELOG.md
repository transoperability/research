# Changelog

## 1.0.2 (2026-12-24)

Edits applied following post-release review:

- **Self-contained definitions (Section 1)**: Added explicit definitions of `W(d, a)`, `f_{d,c}`, `g_c`, forward difference `Delta`, the failure window at `(m, k)`, the jump index `k*(m)` (fixing notation for `k_pre(o) = k*(m_o - 1)` and `k_res(o) = k*(m_o)`), `D_o`, and endpoint spans `L_pre(o)`, `L_res(o)`.
- **Sampled-probe scope & Conjecture 5**: Narrowed claims in the Abstract, Theorems 1 and 3, Figure 1 caption, and Open Questions to match the verifier's exact coverage (outer brackets plus left, midpoint, and right interior probes). Separated unprobed interior `c` non-positivity and contiguity into **Conjecture 5**, and qualified width records (`36`, `37`, `183`) and `L_res(231) = 35` as within the sampled-probe verification of this series.
- **References & metadata**: Added `doi:10.5281/zenodo.25461831` for the defect-ratio framework and Concept DOI `doi:10.5281/zenodo.25544420` (with v1.0.2 and v1.0.0 record DOIs) for the preceding 251-transition paper. Aligned PDF metadata keywords with `CITATION.cff` and `README.md`.
- **Tail definitions & macro-block wording (Theorem 2)**: Defined `density = plateaus / orders` and `slope = (2*orders + plateaus) / orders`, updated the macro-block partition statement to match the script directly, and noted the right-panel slope definition in the Figure 1 caption.
- **Verifier (`verify_h173.py`) & runtime notes**: Added strict CLI argument parsing (unknown flags print usage to stderr and exit with status `2`), `--help`, and a `--negative` mutation control (decrements `o = 257`'s `c_res,hi` from `13767` to `13766` and verifies Check 5 fails with exit code `1`). Updated Section 1 and `README.md` with measured single-core runtime (`~3–4 min` for `--part 5`).

## 1.0.1 (2026-12-23)

Edits applied following post-release review (`verify_h173.py` and `fig1_h173.png` unchanged from v1.0.0):

- **Figure 1 caption**: Corrected the right-panel description so it lists all ten zeros `o in {213, 218, 223, 228, 233, 238, 243, 248, 253, 258}` across `o = 210..260` (noting `253` and `258` are highlighted). Updated Theorem 2 and the Abstract to state all sixteen step-5 tail zeros `o in {183, 188, ..., 258}` across `9 <= o <= 260`.
- **Conjecture 4**: Corrected the intermediate non-jump active index formula to `k = 2m - 10 + o` and extended the stated range to `0 <= o <= 260` (with `m_0 = 6`) so `o = 0` (`m = 7, 8, 9`) is included.
- **Section 1 definitions**: Added explicit definitions of `W(d, a)`, `g_c`, `f_{d,c}`, forward difference `Delta`, reset window, and plateau duration `D_o`.
- **Header & metadata**: Updated Page 1 author block to include both `.com` and `.org` URLs, labeled Concept DOI `10.5281/zenodo.25546431` and previous version v1.0.0 (`10.5281/zenodo.25546432`), updated `CITATION.cff` (`version: "1.0.1"`, placeholder DOI `10.5281/zenodo.25590451`, `type: article`), and regenerated `SHA256SUMS`.

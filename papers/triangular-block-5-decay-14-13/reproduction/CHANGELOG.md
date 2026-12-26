# Changelog

## Version 1.0.3 (2026-12-25)

- **Pre-flight release-name gate fix:** Renamed the negative-control output token in `verify_h148.py` (and matching references in `README.md` and `CHANGELOG.md`) to plain-English `NEGATIVE_CONTROL: PASS (mutations=2/2 caught; returning exit 1)` and `negative_control[1/2]`. Re-verified `--negative` in both isolated modes (`-I -B` and `-I -B -O`, exit 1, byte-identical output).
- **Version bump:** Updated package folder, `main.tex`, `CITATION.cff`, `README.md`, `CHANGELOG.md`, and `SHA256SUMS` to `1.0.3`.
- **Unchanged:** All mathematical proofs, body text, `fig1_h148.png`, and probe logic in `verify_h148.py` are unchanged from v1.0.2.

## Version 1.0.2 (2026-12-25)

- **Probed-bracket terminology (aligned with actual probe scope):** Replaced `admissible` with `probed bracket` (endpoints and midpoint `<= 0`, outer neighbours `> 0`; interior beyond probes not checked) across Abstract, Section 1, and Theorem 1; tied `L_pre`/`L_res` definitions explicitly to Table `tab:tail`.
- **Series scope alignment:** Updated Section 1 opening reference to earlier papers (`m=883, 955, 1004`) from `certified` / `locked` to `recorded ... under the same probe scope`.
- **Figure 1 caption count fix:** Distinguished the seven large cycle-head jump arrows drawn in panel (a) (`o=16,20,24,29,34,39,44`) from all nine cycle-head bars (`D_o=25`, `Delta L_res(o) > 0`, `o=9,12,16,20,24,29,34,39,44`) in panel (b).
- **Abstract terminology & Section 4 replay note:** Clarified `"blow-up defect ratio staircase"` as series-internal terminology for `(g_c, f_{c-k,c})`; noted wall times are environment-dependent and cited invariant tokens (`SAMPLE probes=59 bad=0`, `5/5 checks PASSED`).
- **Verifier (`verify_h148.py`):** Added a second perturbation (`m_48: 1076 -> 1077`) to `--negative`, reporting `mutations=2/2` and exiting with status `1`.
- **Metadata & Page 1 erratum fix:** Actually removed `B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT` from `pdfkeywords` and added `https://www.transoperability.org/` to Page 1 (*erratum:* the v1.0.1 changelog prematurely claimed both were already applied). Removed hardcoded v1.0.1 self-DOI line from Page 1 and `README.md`, updated `CITATION.cff` (`version: "1.0.2"`, placeholder `doi: "10.5281/zenodo.25619499"`, v1.0.1 listed as previous version), and aligned `README.md` (`CITATION.cff` line and negative-control output token).

## Version 1.0.1 (post-release review)

- **Scope narrowed to probed range:** Abstract, Theorem 1, Table 2 (`tab:verify`), and `README.md` now state precisely that window endpoints, midpoint, and outer neighbours are probed at the 48 jump pairs, next-gap clearance `k+1` is probed at three indices per jump pair, and boundary `(6, 2)` is checked over its full interior `[8, 16]` and outer neighbours. Window interiors beyond these probes, `k >= k* + 2`, and non-jump orders are explicitly marked as not certified here.
- **Object definitions completed:** Narrowed `W(d, a)` domain to `d >= 1, a >= 2` (noting `d >= 3` in every evaluated summand), added closed definitions for `g_c(a)`, `f_{d,c}(a)`, `L_pre(o)`, and `L_res(o)`, and clarified `k*(m)` as the largest admissible index found within the probed band. Added explicit explanation that the 49 plateaus include the initial plateau `o = 0` (`6 <= m <= 9`).
- **Qualifiers and conditional Corollary:** Replaced `"all-time maximum reset width"` with `"largest reset width seen up to o = 48"` in the Abstract and Section 1. Rewrote Corollary `cor:1100` conditionally as a threshold test pending `D_48 = 24` (`m_49 = 1100`) and `Delta L_res(48) = -4`.
- **Verifier upgrades (`verify_h148.py`):** Added `--sample` (59 exact probes covering `o = 46..48` plus `(6, 2)` full interior `[8, 16]`) and built-in `--negative` control (perturbs `o = 48` `cmax_res` `2413 -> 2414` and catches failure with exit code `1`). Zero `assert` statements, zero floating-point operations.
- **DOIs, literature anchor, and metadata:** Added DOIs to references `self_h145` (`10.5281/zenodo.25537552`), `self_h146` (`10.5281/zenodo.25537645`), and `self_h147` (`10.5281/zenodo.25546855`); added Hausdorff (1921) complete-monotonicity anchor with explicit sign direction; added cutoff-dependence note for `643/315` in Theorem 2. Fixed `README.md` Concept DOI from series DOI `10.5281/zenodo.24763403` to paper Concept DOI `10.5281/zenodo.25547283` (listing Series Concept DOI separately). Updated `CITATION.cff` to v1.0.1 with placeholder version DOI and explicit Concept DOI identifiers. Replaced `pdfkeywords` with topic keywords and narrowed Acknowledgments.
- **Header alignment:** Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on page 1.

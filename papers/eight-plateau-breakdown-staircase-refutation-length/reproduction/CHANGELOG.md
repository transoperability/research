# Changelog

## 1.0.3 (2026-12-24)

Revisions following post-release review of v1.0.2 (`doi:10.5281/zenodo.25564896`; Concept DOI `doi:10.5281/zenodo.25535537`):

- **Metadata alignment (`main.tex`):** Actually removed the stale `pdfkeywords` line from `main.tex` and added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on the Page 1 author block so the source matches the changelog record; updated `CITATION.cff` to `version: "1.0.3"` with placeholder archive DOI `10.5281/zenodo.25581829` (omitting `date-released`).
- **Wording & theorem precision:** Clarified the Abstract phrasing to `up to m = 24 (with the jump into m = 25)`; qualified the Hausdorff (1921) reference in Section 1 as the `a = 2` shadow of the complete-monotonicity condition; added explicit item (3) to Theorem 1 covering all `k > k_max(m)` via `c*(m, d)` and `verify_allk_h135.py`; clarified the `Acknowledgments.` sentence.
- **README.md:** Documented that `verify_h135.py --negative` is a self-check that exits `0` when the perturbation at `m = 85` is caught.
- **Unchanged:** `fig1_h135.png`, `verify_h135.py`, and `verify_allk_h135.py` remain byte-identical to v1.0.2 (all certified counts and `7,745,160` pairs unchanged).

## 1.0.2 (2026-12-23)

Revisions following post-release review of v1.0.1 (`doi:10.5281/zenodo.25555589`; Concept DOI `doi:10.5281/zenodo.25535537`):

- **Abstract scope precision**: Explicitly stated that $k_{\max}(m)$ is maximal over all $k$ for the truncated search $c - k \in [2, 49]$ in the definition.
- **References and context**: Added a `References` section citing the research series (`doi:10.5281/zenodo.24763403`) and Hausdorff (1921, *Math. Z.* 9, 74–109, 280–299); added origin sentence in the Introduction for $W(d, a)$ as the blow-up defect multiplicity of $C_4$-free graphs and cited the earlier $m = 24$ computation.
- **Wording precision**: Softened "quadratic fit" for $Q(o) = 7 + \binom{o}{2}$ ($1 \le o \le 5$) to "five-point coincidence", and qualified the Figure 1 caption as "trigger counterexample $m = 33$".
- **Verifiers**: Removed the dead dry-check loop and stale `B = 96` docstring note from `verify_allk_h135.py` (retaining the full `B = 256` certified scan unchanged). Added a `--negative` self-check mode to `verify_h135.py` that perturbs the expected window at $m = 85$ and confirms detection.
- **Metadata & house block**: Stripped stale PDF keyword metadata from `main.tex`, updated the Page 1 author block to include both `https://www.transoperability.com/` and `https://www.transoperability.org/`, updated `CITATION.cff` (`type: article`, placeholder DOI `10.5281/zenodo.25564896`, omitted `date-released`), and updated `README.md`.
- **Unchanged**: `fig1_h135.png` remains byte-identical to v1.0.1.

## 1.0.1 (2026-12-23)

Revisions following post-release review of v1.0.0 (`doi:10.5281/zenodo.25535538`; Concept DOI `doi:10.5281/zenodo.25535537`):

- **Proof of Theorem 1 (maximality of `k_max(m)`)**: Added an analytic monotonicity threshold `c*(m, d)` (with `max c*(m, d) = 6,828` at `(90, 49)`) and certified 256-bit scaled integer verification across all `7,745,160` remaining pairs `k_max(m) < k < c*(m, d) - d`, shipped in `verify_allk_h135.py` (0 fallbacks, 0 non-positive values).
- **Remark 4 (pre-jump ceiling wording)**: Corrected the statement that the pre-jump ceiling begins to rise at `o = 6`; it rises starting at `m = 34` (`11, 11, 11, 12, 13, 15, 18`), while the reset length turns upward at `m = 65` (`3`) and `m = 85` (`4`).
- **Unchanged**: `verify_h135.py` and `fig1_h135.png` remain byte-identical to v1.0.0.

## 1.0.0 (2026-12-23)

- Initial public release (`doi:10.5281/zenodo.25535538`).

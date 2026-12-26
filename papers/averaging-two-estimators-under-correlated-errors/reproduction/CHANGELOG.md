# Changelog

## 1.0.4 (2026-12-26)

Revision following post-release review of public version 1.0.3 (`doi:10.5281/zenodo.25633768`).

- **Metadata alignment (`main.tex`):** Actually applied the two page-1/PDF metadata edits described in the 1.0.3 changelog: added `www.transoperability.org` to the page-1 author block and removed non-topic keywords (`B2AGI, Transoperability, Theory of Transoperability, ToT`) from `pdfkeywords`.
- **DOI header hygiene (`main.tex`, `CITATION.cff`, `README.md`):** Removed the version-specific DOI line on page 1 (and the `
olinkurl` formatting), retaining the Concept DOI (`10.5281/zenodo.25522269`) and previous public versions (`1.0.3`: `10.5281/zenodo.25633768`, `1.0.2`: `10.5281/zenodo.25616222`, `1.0.1`: `10.5281/zenodo.25546466`, `1.0.0`: `10.5281/zenodo.25522270`).
- **Boundary penalty corollary and abstract label (`main.tex`):** Added Corollary 4 (`Boundary Penalty and the Harm Threshold`) with full algebraic proof immediately before Example 5, and clarified in the abstract that `(a,b,c)=(1,4,2)` lies in the boundary regime (`c >= min(a,b)`).
- **Verifier unchanged:** `verify_cross_moment.py` is byte-identical to version 1.0.3.

## 1.0.3 (2026-12-25)

Revision following post-release review of public version 1.0.2 (`doi:10.5281/zenodo.25616222`).

- **DOI header consistency (`main.tex`, `README.md`, `RUN_RECORD.md`):** Removed the contradictory "version DOI pending assignment" line and replaced no-link URL macro links with standard clickable DOIs pointing to the concept record (`10.5281/zenodo.25522269`) and previous public versions (`1.0.2`: `10.5281/zenodo.25616222`, `1.0.1`: `10.5281/zenodo.25546466`, `1.0.0`: `10.5281/zenodo.25522270`).
- **Open Question definitions and forecast combination puzzle citation (Section 6, Bibliography):** Clarified that $\Sigma = \mathbb{E}[ee^\top]$ is the error second-moment matrix (covariance only in the zero-mean case), defined the oracle weight $\lambda^* = \arg\min_{\lambda \in \Delta_{k-1}} \lambda^\top \Sigma \lambda$, specified the operator-norm and deterministic/high-probability threshold form, and cited Smith and Wallis (2009), *A Simple Explanation of the Forecast Combination Puzzle*, `doi:10.1111/j.1468-0084.2008.00541.x`.
- **Proof clarity and scope notes (Section 1, Proposition 4):** Made the line-segment IVT path and envelope bound explicit in Proposition 4(3), removed the unreferenced sensory-cue remark, and added the search date (December 2026) and scope boundary to the prior-literature statement.
- **Metadata hygiene (`main.tex`, `CITATION.cff`):** Added `www.transoperability.org` to the page-1 author block, set `pdfauthor={Henry Chan Jung}`, removed non-topic keywords from `pdfkeywords`, and changed `CITATION.cff` to `type: article` with `date-released: "2026-12-25"`.

## 1.0.2 (2026-12-24)

Revision following post-release review of public version 1.0.1 (`doi:10.5281/zenodo.25546466`).

- **Title framing and Cha–Cho attribution (Title, Abstract, Section 1, Section 4):** Replaced the subtitle "Repeated-Distillation Growth" with "Additive Error-Chain Growth"; stated explicitly in the Abstract that the chain envelope is proved under an additive error model; clarified that Cha and Cho (2025) study a precision–recall trade-off in generative-model distillation rather than repeated-round error accumulation, so the additive chain of Section 4 is a stylized assumption rather than a consequence derived from their work.
- **Verifier coverage precision (Abstract, Table 1, Open Question item 1, README):** Separated the `600` general penalty checks (Eq. `pen-gen`, nondegenerate pairs with `D > 0` and `a + b > 0`) from the `392` interior closed-form penalty checks (Eq. `pen-int`), and stated explicitly that the sharpness construction and monotonicity remark are proved analytically rather than by the script.
- **Domain guards (Section 3):** Added explicit preconditions `D > 0` and `a + b > 0` to the opening sentence of Section 3, and scoped the monotonicity remark after Example 4 to variations that remain in the interior regime `c < min(a, b)` and feasible `|c| <= sqrt(ab)`.
- **Open Question item 2 (Section 6):** Defined the plug-in simplex weight `hat{lambda}* = argmin_{lambda in Delta_{k-1}} lambda^T hat{Sigma} lambda` and introduced the positive oracle gain `gamma = min{min_i Sigma_{ii}, k^{-2} 1^T Sigma 1} - (lambda*)^T Sigma lambda* > 0`.
- **Conventions and hygiene:** Noted the Bates–Granger weight convention (`(b-c)/D` on the first forecast vs. `lambda` as weight on `V`) and clarified `c = E<U,V>` as cross-moment (covariance only when zero-mean); promoted sharpness of `[0, t^2 v]` into Proposition 4 part (3) with `[0, 2pi)` specified for the uniform phase; added `--negative` self-check and unknown-argument rejection to `verify_cross_moment.py`; removed `microtype` dependency; updated house metadata and `CITATION.cff` (omitting pre-deposit `date-released` and `doi`).

## 1.0.1 (2026-12-22)

Revision following post-release review of public version 1.0.0 (`doi:10.5281/zenodo.25522270`).

- Corrected additive-chain linear law phrasing, scoped `[0, t^2 v]` sharpness to `t >= 2` and `dim H >= 2`, corrected penalty monotonicity remark, added boundary linear term to Open Question item 3, and added version/previous-DOI header.

## 1.0.0 (2026-12-22)

Initial public release (`doi:10.5281/zenodo.25522270`).

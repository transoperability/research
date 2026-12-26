# Changelog

## 1.0.4 (2026-12-26)

- Post-release review revision of v1.0.3 (`10.5281/zenodo.25628609`, Concept DOI `10.5281/zenodo.25579995`):
  1. **Must-Fix 1 (CRITICAL):** Restored conditional qualification in three places (Abstract `Consequently...`, Main Theorem transition sentence, Step 6 closing sentence) and clarified that the dual-density obligation is needed only under the standing assumption `$\det(f_1,f_2,f_3)=0$` (bodies such as the cube are closed directly by the escape lemma).
  2. **Must-Fix 2:** Reframed Open Question (a) and the verification-scope table header from formalization-only to proof obligations (`(A)--(C)` and dual density unproved).
  3. **Must-Fix 3:** Removed organizational labels (`B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT`) from `paper/main.tex` `pdfkeywords`, added `www.transoperability.org` alongside `.com` in the page-1 header, removed the own-version DOI line on page 1 (updating previous-version pointer to v1.0.3 `10.5281/zenodo.25628609`), bumped `CITATION.cff` to `1.0.4`, and distinguished deposited v1.0.3 PDF facts from historical and v1.0.4 candidate builds in `RUN_RECORD.md`.
  4. **Must-Fix 4:** Added the Brunn–Minkowski log-concavity continuity proof and `$L_{\mathrm{seg}}$` exclusion limit-zero proof for the Step 4 chord length.
  5. **Recommended 2:** Added the positive-`$\mathcal{H}^2$`-measure facet intersection with full-measure `$D$` in Step 5.

## 1.0.3 — 2026-12-25 (post-release review of v1.0.2)
- **Must-Fix 1 (CRITICAL — conditional status):** Qualified the main conjecture claim in the Abstract and Theorem 1 as conditional on the three measure-theoretic obligations (A)–(C) in Step 3 and the dual-density condition `closure(F_D) = bd(B^o)` in Step 5.
- **Must-Fix 2 (CRITICAL — Step 5 dual density):** Restricted Step 5 conclusion to supporting functionals in `closure(F_D)`, noted that `closure(F_D) = bd(B^o)` fails for general convex bodies (e.g., cube has six face normals), and recorded it as an explicit open obligation.
- **Must-Fix 3 (CRITICAL — Step 6 & Open Questions):** Downgraded `Settled:` to `Conditional:` and aligned Step 6 with the `closure(F_D)` scope.
- **Must-Fix 4 (metadata & record hygiene):** Fixed duplicated `.com` URL in the author header (now `.com · .org`), removed organizational labels from `pdfkeywords`, updated `README.md` Scope Notice to state conditional status, updated `CITATION.cff` and `paper/main.tex` to `1.0.3` (previous v1.0.2 `10.5281/zenodo.25618127`), and refreshed `RUN_RECORD.md`.
- **Recommended 1 & 3:** Replaced unproved "decreases continuously" in Step 4 with "varies continuously ... to a value <= 1 at t_max", and replaced undefined `D` in Step 3 obligation `(C)` with `S \setminus L_{seg}`.

## 1.0.2 — 2026-12-25 (post-release review)
- Replaced Step 5 in `paper/main.tex` with a Hausdorff-continuity transfer from dense smooth tangent sections (`D`) to all supporting functionals in `closure({f_p : p in D})`, explicitly noting the dual-density closure obligation `closure(F_D) = bd(B^o)`.
- Added explicit measure-theoretic proof obligations (A)–(C) and bi-Lipschitz radial-projection note for Ewald–Larman–Rogers in Step 3.
- (Note: Step 4 chord-length statement was tightened in v1.0.3 to remove unproved monotonicity.)
- Updated Step 6 to state Olovjanishnikov's theorem (Theorem O) directly without an unverified theorem number, corrected `Scalar6Agent2026` author attribution to `S. R. Etesami and B. Touri`, and added `Olovjanishnikov1941`, `JordanVonNeumann1935`, `Reidemeister1921`, and `GGJC2021` (`arXiv:2107.14755`) to References.
- Added Remark 1 on quantitative `eps` dependence after Lemma 1, topical `pdfkeywords` in `hyperref`, and corrected the Lean 4 theorem count from `11` to `13` across `paper/main.tex`, `README.md`, and `RUN_RECORD.md`.
- Replaced boolean-flip mutation branches in `scripts/audit_hk_nonellipsoidal.py` (`--mutate 1..4`) with real input mutations (`xi=1`, `v=(1,1,4)`, `z1=(0,0,1)`, `t=Fraction(1)`).
- Updated version metadata to `1.0.2` (December 25, 2026; Concept DOI `10.5281/zenodo.25579995`, previous version 1.0.1 `10.5281/zenodo.25612153`).

## 1.0.1 — 2026-12-24 (post-release review)
- Replaced the Fubini/Coarea justification in Section 3, Step 3 (`paper/main.tex`) with the full coarea-Jacobian argument on $E_2 = \{(p_1, p_2) \in \mathcal{I} : p_1 \in S \setminus L_{\mathrm{seg}},\, p_2 \in N\}$, isolating the level sets $f_1(p_2) = 0$ and $f_1(p_2) = -1$ and concluding $f_1(x(s))$ is constant along $\Gamma(p_1)$ by the Lipschitz curve derivative argument. Theorem 1, display (2), and Steps 4–6 are unchanged.
- Bumped version to `1.0.1` on page 1 with prior version reference (`10.5281/zenodo.25579996`).

## Version 1.0.0 (December 24, 2026)
- Initial release candidate resolving Section 6.3 (p. 12) of Proskurnikov and Zabarianska (`arXiv:2611.21656v1`).
- Enforces adjacent-work split citing Hegarty–Ognissanti–Wedin (`arXiv:2610.03229v2`) and scalar six-agent periodic solutions (`arXiv:2610.20783v1`) as distinct heterogeneous-radius background.
- Explicitly separates machine-checked algebraic identities/witnesses from continuum convex-geometric steps proved analytically in prose.

## Revision Notes (1.0.0-rc2, December 24, 2026)
- Removed draft/internal status labels from `CHANGELOG.md`, `README.md`, `RUN_RECORD.md`, and `scripts/audit_hk_nonellipsoidal.py`.
- Added DOI `10.1112/s0025579300002655` to the Ewald–Larman–Rogers (1970) bibliography entry (`ELR1970`).
- Refreshed `SHA256SUMS` and audit internal digest after script comment cleanup.

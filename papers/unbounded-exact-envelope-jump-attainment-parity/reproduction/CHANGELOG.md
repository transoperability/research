# Changelog

## 1.0.5 (December 25, 2026)
- Removed duplicate superseded DOI line (25603824) in `README.md`.
- Updated PDF `pdfkeywords` metadata to topical mathematical keywords only.
- Clarified Proposition 2 proof for $a^*(h)$: explicitly justified reducing $ax + bg_1 + c_3 h < mh$ to $c_1 = b \bmod 2 \in \{0,1\}$ via $2g_1 = x$ (giving $c_3 < m$), and replaced $w_1(g_1)$ with $w_1(k+1) = g_1$.

## Version 1.0.4 (December 25, 2026)

Revisions applied following post-release review of Version 1.0.3 (`doi:10.5281/zenodo.25603824`):

- **Verification scope & companion DOIs:** Narrowed the Section 4 opening claim from "All claims are certified" to "The finite-range claims are certified" (clarifying that Theorem 1, Proposition 2, and the ceiling chain are proved in the text and sampled by C4--C5 on stated finite ranges), narrowed the Notation warning attribution to `M^{ray}(S)=14`, and added DOIs to the two companion references (`doi:10.5281/zenodo.25428340`, `doi:10.5281/zenodo.25428764`).
- **Initial-segment property & preliminaries:** Added the initial-segment lemma proving `{m : mg = w_S(mg mod x)} = {0, ..., lb_S(g)}`, justifying stopping at the first failure in `lower_bound` and in the Proposition 2 proof. Added explicit one-line justifications for finiteness of `lb_S(g)` and universal base monotonicity `lb_S(g_j) <= lb_{S_0}(g_j)`.
- **Proposition 2 proof tightening:** Completed the `w_0(m) = mg_2` parity/wrap argument for `1 <= m <= k`, the `h \notin S_0` size argument, and the `g_2 > k(k+2) >= mh` exclusion bound.
- **Remark 1 & verifier hardening:** Scoped the odd-branch inequality `h < w_0(r)` for `r in Ev(h)` to `m = 1, ..., 40` and verified it directly inside check C3. Added strict CLI argument validation in `verification/verify_pure_ray_envelope.py` (unknown flags exit with code `2`).
- **Metadata & wording:** Cleaned PDF keywords to domain terms only, replaced "zero `/`, `//`, `%`" with "zero division operators", and updated header/footer to Version 1.0.4 (`December 25, 2026`).

## Version 1.0.3 (December 23, 2026)

Revisions applied following external scholarly audit of Version 1.0.2 (`doi:10.5281/zenodo.25553511`):

- **Notation disambiguation (CRITICAL):** Renamed the pure-ray boundary envelope globally from `M^*_{env}(S)` to `M^{ray}(S)` (`\Delta M^{ray}`), and updated title, abstract, At a Glance, Figure 1, and captions accordingly. Added an explicit warning after the definition distinguishing `M^{ray}(S)` from the optimal coordinate envelope `M^*_{env}(S)` of companion papers with the concrete counterexample `S = <7, 2, 3>` at pivot `x = 7` (`M^{ray}(S) = 14 > 10 = M^*_{env}(S)`, certified by new check C9).
- **Extended pure-integer verification (CRITICAL):** Extended the bundled verifier from `m <= 6` to `m <= 40` (`k <= 81`) for both branches (checks C2, C3, C4, C7, C8) and from `k <= 5` to `k <= 40` for the contrast family (check C6), eliminating unverified range claims. Renamed the script to `verification/verify_pure_ray_envelope.py` and cleaned legacy docstring tags.
- **Proof & scope precision:** Scoped `|G_0| = 2` minimality to the certified range `k <= 81` (conjectured for all `k >= 1`), noting unconditional proof of `|G_0| = 1` impossibility (Theorem 1). Added a complete universal proof of the negative-jump contrast family (`Proposition 2`) for all `k >= 2`, including `L_0(g_1) = L_1(g_1) = 1`, `L_0(g_2) = k`, `L_1(g_2) = 0`, and `a*(h) = k`.
- **Definitions, search bounds & citations:** Added a one-line finiteness and `a*(h) >= 1` proof after the definition of `\lb_S(g)`, stated the exact search range of C5 (`306` extensions), added primary citations to Apery (1946) and Sylvester (1882), and updated `README.md` (removed stray duplicate DOI line, fixed `SHA256SUMS` name).
- **Header:** Updated title-page header to `December 23, 2026 · Version 1.0.3` and retained `Previous public version (1.0.2): doi:10.5281/zenodo.25553511`.

## Version 1.0.2 (December 22, 2026)

Revisions applied following post-release review of Version 1.0.1:

- **Abstract (p. 1):** Replaced unqualified phrasing with certified-range statement referencing Proposition 1.
- **Section 2 opening sentence (p. 1):** Replaced "realizing arbitrarily large" with certified-range wording.
- **Remark 1 (p. 2):** Disambiguated "each base Apery representative w_0(r) for r in Ev(h)".
- **Header:** Updated version label to Version 1.0.2.

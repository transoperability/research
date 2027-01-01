# Changelog

## Version 1.0.2

### Mathematical & Scope Refinements
- **Conditional Zonoid Equivalence Consistency (Abstract, Section 1, Corollary 4.3):** Marked the zonoid-closure equivalence $M_{p,q}(a,b,c) \in \overline{\mathcal{Z}_{p+q}^{\mathrm{full}}}$ explicitly as conditional on the inclusion chain (1) in the Abstract display, the Section 1 Theorem 4.2 summary bullet, and Corollary 4.3 (and its Section 1 bullet), matching Theorem 4.2 verbatim.
- **Closed-Form Interior Shift Parameter (Theorem 4.2, eq. (9)):** Replaced the intermediate value theorem existence step in Theorem 4.2 with the explicit closed-form quadratic root $\Delta a = \frac{b_0 - 2 r d_1 + \sqrt{b_0^2 + 4 r d_1 b_0 (d_1 a_0 - 1)}}{2 r d_1^2} \ge 0$ valid uniformly for both $p = 2 < q$ and coprime $3 \le p < q$ (since $d_1 a_0 = 1 + \mu / ((p-1)\lambda) > 1$), writing out the $p = 2$ interior sweep explicitly and noting the block-swap invariance $(p, a) \leftrightarrow (q, b)$.
- **Equality Classification & Single-Vertex Optimality (Remark 3.4):** Added a concise remark proving that $\mu = 2\lambda$ in Lemma 3.2(a) holds if and only if $q = p + 1$ (where the $\delta_{\{0\}}$ shift coefficient vanishes), and combining Theorem 2.3(a) with Theorem 3.3 to observe that the minimum number of symmetry-broken vertices at the coprime ceiling is identically $1$.
- **Proof & Exposition Polish (Theorem 4.2, Open Question 1, References):** Replaced the Cauchy interlacing reference in Theorem 4.2 (iii) $\Rightarrow$ (i) with the one-line Courant--Fischer min-max argument on the codimension-$1$ hyperplane $\mathbf{1}^\perp$; tightened the Abstract to under 200 words; polished Open Question 1 phrasing; added Concept DOI `10.5281/zenodo.25404797` to the `Jung26Zon` reference; standardized the title-block author/date formatting and the AI-use disclosure paragraph.

### Verification & Archive Parity
- **Verifier Upgrade (`scripts/verify_spsq_dcut.py`):** Extended Check 2 to certify the $\mu = 2\lambda \iff q = p + 1$ classification (37 cases) and $d_1 a_0 > 1$ across all 431 coprime pairs $3 \le p < q \le 40$; added Check 5 certifying the closed-form quadratic $\Delta a$ formula identically across 48 exact rational test points via integer square roots (`math.isqrt`).
- **Build & Checksum Parity:** Synchronized exact deterministic `pdflatex` (`pdfTeX-1.40.24`) PDF byte size and SHA-256 checksums across `README.md`, `RUN_RECORD.md`, `manifest.json`, and `SHA256SUMS` (renamed from `SHA256SUMS` to match documentation).

## Version 1.0.1

### Prior-Work Attribution & Scope Corrections
- **Prior-Work Attribution (Abstract, Section 1, Open Question 1, References):** Cited the prior companion deposit *Bezout Diagonal Cut Realizations of Bipartite-Symmetric Lorentzian Matrices* (`doi:10.5281/zenodo.25404542`, 19 December 2026) and reframed this paper as an independent, self-contained explicit proof. Cited *Arithmetic Obstructions to Diagonal Cut Realizations of Multi-Block Lorentzian Matrices* (`doi:10.5281/zenodo.25404620`, 19 December 2026) in Open Question 1.
- **Inclusion Chain Attribution & Conditionality (Abstract, Section 1, Theorem 4.2):** Attributed the inclusion chain $\mathcal{D}\mathrm{CUT}_n \subseteq \overline{\mathcal{Z}_n^{\mathrm{full}}} \subseteq \mathcal{L}\mathrm{or}_n^+$ explicitly to the companion preprints and stated explicitly that condition (iv) is conditional on that chain while (i) $\Leftrightarrow$ (ii) $\Leftrightarrow$ (iii) is proved unconditionally and self-containedly.

### Self-Contained Proof Upgrades & Verification
- **Self-Contained Spectrum & $p = 2$ Proof (Proposition 2.2, Lemma 4.1, Theorem 4.2):** Added a direct block-eigenvalue proof of $M_{p,q}(a,b,c) \in \mathcal{L}\mathrm{or}_{p+q}^+ \iff ab/c^2 \le pq/((p-1)(q-1))$ and uniqueness of the boundary nullvector, plus a closed-form single-orbit realization and interior shift for $p = 2 < q$.
- **Verifier Extension & CLI Guard (`scripts/verify_spsq_dcut.py`):** Added Check 4 certifying the $p = 2$ single-orbit identity for all $3 \le q \le 9$ (35 pairs $(q,t)$) and interior shift at $t = \lceil q/3 \rceil$, plus strict CLI argument validation.

## Version 1.0.0

- Initial release (`doi:10.5281/zenodo.25513012`).

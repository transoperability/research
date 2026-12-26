# Build and Verification Record (Version 1.0.3)

- **Manuscript:** Universal Lorentzianity of Zonoid Projection-Area Matrices, Complete Bipartite Separation in Dimension n >= 5, and the n = 4 Cut-Cone Collapse
- **Version:** 1.0.3
- **Concept DOI:** `doi:10.5281/zenodo.25404783`
- **Previous version:** `doi:10.5281/zenodo.25547679` (v1.0.2)
- **Timestamp (UTC):** 2026-12-23T20:31:30Z
- **PDF file:** `main.pdf` (10 pages, A4, 503939 bytes)
- **PDF SHA-256:** `dad74af74109204524ab40fa92af069bd3c259807f804683426e046cacb40cf0`
- **Producer:** `pdfTeX-1.40.24`
- **LaTeX log:** 0 warnings, 0 overfull boxes, 0 underfull boxes (3-pass `pdflatex`)

## Post-Release Review Revision Summary (1.0.2 -> 1.0.3)

- Added Zenodo Concept DOI (`10.5281/zenodo.25404797`) and Version DOI (`10.5281/zenodo.25404798`) for Reference [5] (`Jung26Zon`), and stated the exact $L \to \infty$ closure/limit scope of `DCUT_n \subseteq \overline{Z_n^{full}}` ($n \ge 3$, $d \in \mathrm{CUT}_n$, positive diagonal $D$) from Theorem 2.1(a,b), Eq. (3) in the Abstract, Section 4, Theorem 4.1, and Theorem 5.1(c).
- Completed the final proof steps in Theorem 2.1 (Cauchy interlacing for principal submatrices and $\varepsilon[0,1]^n$ full-dimensional approximation), Theorem 3.1(a) (supporting-hyperplane extreme-point proof for $V_{p,q}$), Corollary 4.2 (explicit three-orbit triangle-inequality check confirming $(0,2]^2 \subset \mathrm{Met}_5$ and pentagonal facet check), and Theorem 5.1(c) ($\mathrm{DMet}_4^{++} = \mathrm{DCUT}_4^{++}$ and $\overline{\mathcal{K}_4} = \mathrm{Lor}_4^+$).
- Added the discrete-Fourier eigenvalue proof for $C_5(t) \in \mathrm{Lor}_5^+$, citation to Reference [5] for $C_5(t) \in \mathrm{DCUT}_5$, and explicit orbit count for $\sum_{i \in A, j \in B} \delta_{\{i,j\}} = M_{p,p}(2p, 2p, 2p-2)$ in Open Questions; cited `scripts/verify_zonoid_lorentzian.py` with its full path; and synchronized Concept DOI, PDF checksums, and `SHA256SUMS.txt` across the package.

## Exact Rational Verifier Record

- **Verifier:** `scripts/verify_zonoid_lorentzian.py` (unchanged from Version 1.0.2)
- **Verifier SHA-256:** `8aa845efd96c0c58edad02a742cec6b99c3b5f055b48ced9799ab5f7f4708599`
- **Mode `-I -S -B -W error`:** exit 0, empty stderr, stdout SHA-256 `453f6edeb8f890bb4c910414458bda2577d92ed5227eafa1ba4c8326b671ceaa`, final token `ALL CHECKS PASSED`
- **Mode `-I -S -B -O -W error`:** exit 0, empty stderr, byte-identical stdout
- **Negative control (`--negative`):** exit 2, token `FAIL: K_{2,3} inertia mismatch: got (2, 3, 0), expected pos=1`
- **Zero-float AST audit:** 0 float literals, 0 `float()` calls, 0 `assert` statements
- **Manifest check:** `sha256sum -c SHA256SUMS.txt` passed (all files OK in clean-room extraction)

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25648252
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

# Changelog

All notable changes to *Rational Bounds for Symmetric Spectra of 7x7 Locally Positive Semidefinite Matrices* are documented in this file.

## [1.0.1] - 2026-12-24

- **Prior-work attribution corrected:** Replaced erroneous author and title attribution with the actual authors **Jose Acevedo, Grigoriy Blekherman, Sebastian Debus, Seokbin Lee, and Cordian Riener** and exact titles `arXiv:2608.15444v3` (*Eigenvalues of locally positive semidefinite matrices: Non-convexity and Geometry*) and `arXiv:2612.26932v1` (*Eigenvalues of locally positive semidefinite matrices: Frames, Grassmannians, Graphs, and the GTZ Conjecture*).
- **Prior-work theorem scopes corrected:** Clarified that Proposition 2.2 of `arXiv:2612.26932v1` covers $d = 2$ lower bounds only, and Lemma 3.12 establishes $d + k = n$ duality ($t_{n,d,k} = t_{n,k,d}$). Clarified that the $(7,3,2)$ triple-sum lower bound $\alpha_{7,3,2} \ge (3+\sqrt{2})/7$ is proved directly in Theorem 2.
- **Remark 5.5 positioning corrected:** Replaced the erroneous claim of an exhibited $n = 7$ construction at $\alpha = 9/17$ with Remark 5.5's numerical asymptotic conjecture $\alpha \sim 4/(n + 5/9)$ for odd $n \ge 7$, noting that no explicit $n = 7$ construction at $9/17$ is known and that our rational certificate $\alpha = 133/250 = 0.532$ strictly improves upon the regular 7-gon ($\approx 0.543134$) while lying $11/4250$ above $9/17$.
- **Verification scope & dual Gram alignment:** Explicitly separated the four finite rational certificate/polynomial checks performed by `scripts/verify_n7_lpsd_bounds.py` from the analytical proofs in Sections 2–4, aligned Theorem 2 and Section 5 with the exact $2 \times 2$ dual Gram criterion $\alpha I_2 - A_J A_J^\top \succ 0$ checked by the script, and tightened the script docstring accordingly.
- **Mathematical exposition & notation:** Generalized Lemma 1's row-sum inequality to arbitrary $(n, 2, k)$, documented the rational LP origin of the degree-4 Delsarte coefficients $(15/4, 56/25)$, unified $\alpha_{\mathrm{eq}}(7,2,3)$ notation, refined Figure 1 tick spacing, and added topic `pdfkeywords`.
- **Archive & metadata synchronization:** Added `CHANGELOG.md` and in-text *Changes from Version 1.0.0*, unified `CITATION.cff` URL to `https://www.transoperability.com/`, recorded Concept DOI `10.5281/zenodo.25578798` and Previous version 1.0.0 (`10.5281/zenodo.25578799`), and synchronized all file sizes and SHA-256 hashes across `README.md`, `RUN_RECORD.md`, and `SHA256SUMS.txt`.

## [1.0.0] - 2026-12-23

- Initial public release (`doi:10.5281/zenodo.25578799`).

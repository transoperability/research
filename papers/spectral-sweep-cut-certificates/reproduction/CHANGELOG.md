# Changelog

All notable changes to *Exact Small-Graph Certificates for All-Eigenvector Spectral Sweep-Cut Suboptimality on Simple Unweighted Graphs* are documented in this file.

## [1.0.1] - 2026-12-24

- **Prior-work attribution & citations corrected:** Replaced erroneous author/title attribution with **Kyra Gunluk and Thiago Oliveira**, *Polynomial Lower Bounds on Eigenvector Sweeps for Sparsest Cut* (`arXiv:2612.36995v1`, December 2026), and replaced unverified page-number citations with theorem, lemma, and section references.
- **Subdivision transfer proof closed & verification scope separated:** Added an explicit case split in Theorem 3 (Step 3) handling singleton/subdivision-only cuts ($\phi(S) = 1 \ge w_{\min}/m$) vs. cuts that split the original vertex set (reduced to $G(n)$ via Lemma 6.2 of Gunluk--Oliveira). Clarified throughout that the verification script checks the multigraph Laplacians of $G(n)$ while the transfer to $H(n)$ is analytical.
- **Davis--Kahan constant upgraded (`4 -> 8`) & strict $\lambda_3 < B$ certified:** Upgraded the pointwise non-separation inequality to $(x_p - x_q)^2 \gamma_k^2 d_{\min} > 8\rho_k^2$ with a self-contained derivation in Theorem 3 (Step 2) and in `verify_sweep_cut_certificates.py`. Added exact rational certification of $\lambda_3 < B$ via the symmetric residual bound across all five instances.
- **Verifier strengthened & accelerated:** Added pure-rational Taylor-enclosure verification confirming that the hardcoded $\delta_j$ arrays match the cosine-modulation formula; expanded `--negative` mode to test three independent corruptions (volume imbalance, inertia mismatch, and non-separation failure); optimized sparse pivot-row elimination (~4x speedup).
- **Precision of conditional & counterexample statements:** Unified $\tau$ notation across Section 4, stated Proposition 4 explicitly as conditional on $\tau$-oddness (without claiming an all-$n$ proof that $\lambda_2$ is $\tau$-odd), and tempered the $1 - (r + 2s)/D$ remark in Proposition 7.
- **Metadata & positioning:** Added Remark 2 positioning the barrier lemma against classical Cheeger-type bounds, set topic `pdfkeywords`, added `CITATION.cff`, `CHANGELOG.md`, and in-text *Changes from Version 1.0.0*, and synchronized Concept DOI `10.5281/zenodo.25578928`, Previous public version 1.0.0 (`10.5281/zenodo.25578929`), and all SHA-256 checksums.

## [1.0.0] - 2026-12-23

- Initial public release (`doi:10.5281/zenodo.25578929`).

# Length-Heterogeneous Spinal Overhang: Exact Moment Equilibrium, Top-Two Symmetry, and Homogeneous-Density Rearrangement

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-26 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25657935](https://doi.org/10.5281/zenodo.25657935) · [All versions: 10.5281/zenodo.25637843](https://doi.org/10.5281/zenodo.25637843) · [Zenodo record](https://zenodo.org/records/25657935)

**Keywords:** spinal overhang, block stacking, heterogeneous block lengths, homogeneous density, rearrangement inequality, top-two symmetry, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Classical harmonic block-stacking assumes identical blocks (L_(k) ≡ 1, m_(k) ≡ 1). Relaxing this geometry to arbitrary positive lengths L = (L₁, …, L_(N)) ∈ ℝ_(> 0)^(N) and positive masses m = (m₁, …, m_(N)) ∈ ℝ_(> 0)^(N) in single-wide stacks (one block per layer, no counterweights), we organize and extend exact structural results for the reach x₁ of the top block. For fixed block order, the maximum top-block reach D_N(m, L) = (1)/(2)∑_k=1^N m_k L_k / M_k (M_k = ∑_j=1^k m_j) coincides with the no-counterweight case (p = 1) of Gmeiner–Schulz; we derive an exact slack identity with explicit penalty coefficients m_(k + 1)/M_(k + 1) showing automatic physical contact (δ_(k) < L_(k)) and left-edge stability at the unique optimum. For homogeneous constant-density blocks (m_(k) = ρL_(k)), the optimality of the non-increasing (widest-on-top) order is due to Treeby; we prove a closed adjacent-transposition identity for D_N^hom(L) = (1)/(2)∑_k=1^N L_k^2 / S_k (S_k = ∑_j=1^k L_j), establish top-two invariance (L₁ ↔ L₂), prove the minimizing non-decreasing order together with uniqueness modulo swapping L₁, L₂, and record the general (m, L) adjacent-swap identity connecting to Gmeiner–Schulz Lemma 2. Finally, we prove the strict total-length ceiling D_N^hom(L) < (1)/(2)∑_k=1^N L_k for N ≥ 2 (and D_(N)^(hom) < 1 for L_(k) = 2^(−(k − 1)), N ≥ 1), contrast homogeneous top-two symmetry against uniform-mass asymmetry, Under a uniform stability margin s_(k) ≥ ϵ > 0, the penalty coefficient 1 + ∑_j=2^N m_j/M_j is independent of L and is uniquely minimized (maximized) by non-increasing (non-decreasing) mass. All formulas are verified on the tested grid N ∈ {20, …, 31} (plus exhaustive uniform-margin swap checks for N = 2–5 and extrema for N = 2–8, with 3 negative controls) in pure exact rational arithmetic.

Open question. (1) When counterweights are allowed, how does the optimal placement of homogeneous length-heterogeneous blocks depart from Treeby’s non-increasing order? (2) For general (m, L), how large can the gap be between a locally swap-optimal order satisfying (in the paper) ≥ 0 and the global optimum? Start here. Run python3 -I -B verification/verify_release.py and extend the general (m, L) swap loop over permutations of N = 4–6 rational blocks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| length-heterogeneous-spinal-overhang-exact-moment-reproduction-1.0.5.zip |  | `ac716ad86902213229209a0683b0db5fbff1cd926e80308f609f8c6853c35a0d` | [Zenodo](https://zenodo.org/records/25657935/files/length-heterogeneous-spinal-overhang-exact-moment-reproduction-1.0.5.zip?download=1) |
| Jung_2026_length-heterogeneous-spinal-overhang-exact-moment.pdf |  | `38fa7feecd6ea46ad8076c54eb316e01bc9a5577d59f7393a0bce709396a7ba6` | [Zenodo](https://zenodo.org/records/25657935/files/Jung_2026_length-heterogeneous-spinal-overhang-exact-moment.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `LENGTH_HETERO_PASS thm1=48 thm2=12 gen_swap=12 thm3=13 table=4 unif_slack=580 neg_ctrl=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25657935](https://doi.org/10.5281/zenodo.25657935) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25645806](https://doi.org/10.5281/zenodo.25645806) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25643818](https://doi.org/10.5281/zenodo.25643818) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25641007](https://doi.org/10.5281/zenodo.25641007) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25639017](https://doi.org/10.5281/zenodo.25639017) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25637844](https://doi.org/10.5281/zenodo.25637844) |

## Cite

```bibtex
@misc{jung25637843,
  author = {Jung, Henry Chan},
  title = {Length-Heterogeneous Spinal Overhang: Exact Moment Equilibrium, Top-Two Symmetry, and Homogeneous-Density Rearrangement},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25657935}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

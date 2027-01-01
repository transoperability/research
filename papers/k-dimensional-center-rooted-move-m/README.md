# k-Dimensional Center-Rooted Move_m Routing with Exact Light-Cone Overhead and Complete Tie Classification

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25405684](https://doi.org/10.5281/zenodo.25405684) · [All versions: 10.5281/zenodo.25405683](https://doi.org/10.5281/zenodo.25405683) · [Zenodo record](https://zenodo.org/records/25405684)

**Keywords:** quantum Fourier transform, Move\_m transversal, kD grid routing, center-rooted routing, midpoint conjugation, controlled depth, light-cone lower bound, binomial tie classification, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttMove$_m$ transversal, $k$D grid routing

## Abstract

We tensorize our center-rooted midpoint-conjugation Move_(m) compiler from two dimensions (SELF-W2-P01-OQ4) to arbitrary k-dimensional nearest-neighbor grids G_(n₁ × … × n_(k)) (n_(i) ≥ 2, m = _i=1^k n_i, d_(i) = ⌈log₂n_(i)⌉) rooted at the interior vertex s = (2^(d₁ − 1), …, 2^(d_(k) − 1)). Executing the centered 1D primitive sequentially along axis 1, then in parallel across all n₁ lines along axis 2, and in general across all P_j-1 = _i=1^j-1 n_i strictly vertex-disjoint lines along axis j, uses zero ancillas, exactly m − 1 CSWAP gates, and binary-controlled depth ∑_i=1^k d_i (exact universal optimum log₂m when every n_(i) = 2^(d_(i))). For power-of-two grids with all n_(i) ≥ 4, the total parallel grid-edge swap depth is (1)/(2)∑_i=1^k n_i + (log_2 m - 2k)—shrinking the additive overhead above the kD center light cone to exactly log₂m − 2k uncontrolled layers. In particular, every k-dimensional hypercube grid G_(4^(k)) (m = 4^(k)) achieves zero uncontrolled overhead: exact light-cone depth 2k, exact optimal controlled depth 2k, and exact minimum swap count m − 1 with zero conjugation swaps. For general power-of-two side lengths, the exact total swap count is ∑_j=1^k P_j-1((d_j - 2)n_j + 3). Via an exact adjacent-exchange law, we prove that descending side-length order globally minimizes total swaps across all k! axis permutations, and we classify all ties completely: the number of distinct globally optimal side-length tuples is exactly C(q₄ + q₂, q₄), where q₄ and q₂ count side lengths equal to 4 and 2 (whereas corner-rooted kD routing always has a unique global minimizer). Pure integer Python verification (sys only; zero floats, divisions, or asserts) confirms all formulas, exhaustive permutation sets, binomial tie counts, and 217/217 simulated 3D/4D routes (89/89 checks, dual-mode zero diff, negative control exit status 1).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_k-dimensional-center-rooted-move-m.pdf](Jung_2026_k-dimensional-center-rooted-move-m.pdf) | 113,790 | `aee4ac46b742944dde9549c57ebda26d5fa37f00e67f19f6947481b87a5e9598` | [Zenodo](https://zenodo.org/records/25405684/files/Jung_2026_k-dimensional-center-rooted-move-m.pdf?download=1) |
| k-dimensional-center-rooted-move-m-reproduction-1.0.0.zip | 123,692 | `23b630331360e3646292cbb7d088154a2e08134e7b8b09f605e965aae4a27865` | [Zenodo](https://zenodo.org/records/25405684/files/k-dimensional-center-rooted-move-m-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq5.py` (-ISB, -ISBO): `SUMMARY passed=89 failed=0 routes=217`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405684](https://doi.org/10.5281/zenodo.25405684) |

## Cite

```bibtex
@misc{jung25405683,
  author = {Jung, Henry Chan},
  title = {k-Dimensional Center-Rooted Move_m Routing with Exact Light-Cone Overhead and Complete Tie Classification},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405684}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

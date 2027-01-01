# k-Dimensional Center-Rooted Movem Routing with Exact Light-Cone Overhead and Complete Tie Classification A Technical Note on kD Center-Rooted Routing (v1.0.3)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25789014](https://doi.org/10.5281/zenodo.25789014) · [All versions: 10.5281/zenodo.25405683](https://doi.org/10.5281/zenodo.25405683) · [Zenodo record](https://zenodo.org/records/25789014)

**Keywords:** quantum Fourier transform, Move-m transversal, kD grid routing, center-rooted routing, midpoint conjugation, controlled depth, light-cone lower bound, binomial tie classification, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttMove$_m$ transversal, $k$D grid routing

## Abstract

We tensorize our center-rooted midpoint-conjugation Move_(m) compiler from two dimensions to arbitrary k-dimensional nearest-neighbor grids G_(n₁ × … × n_(k)) (n_(i) ≥ 2, m = _i=1^k n_i, d_(i) = ⌈log₂n_(i)⌉) rooted at the vertex s = (2^(d₁ − 1), …, 2^(d_(k) − 1)), which is a central vertex when every n_(i) is a power of two (for other side lengths it need not be central: it is a corner of G_(3 × 3)). Executing the centered 1D primitive sequentially along axis 1, then in parallel across all n₁ lines along axis 2, and in general across all P_j-1 = _i=1^j-1 n_i strictly vertex-disjoint lines along axis j, uses zero ancillas, exactly m − 1 CSWAP gates, and binary-controlled depth ∑_i=1^k d_i (exact universal optimum log₂m when every n_(i) = 2^(d_(i))). For power-of-two grids with all n_(i) ≥ 4, the total parallel grid-edge swap depth is (1)/(2)∑_i=1^k n_i + (log_2 m - 2k)—shrinking the additive overhead above the kD center light cone to exactly log₂m − 2k depth units. In particular, every k-dimensional hypercube grid G_(4^(k)) (m = 4^(k)) achieves zero uncontrolled overhead: exact light-cone depth 2k, exact optimal controlled depth 2k, and exact minimum swap count m − 1 with zero conjugation swaps. For general power-of-two side lengths, the exact total swap count is ∑_j=1^k P_j-1((d_j - 2)n_j + 3). Via an exact adjacent-exchange law, we prove that descending side-length order globally minimizes total swaps across all k! axis permutations, and we classify all ties completely: the number of distinct globally optimal side-length tuples is exactly C(q₄ + q₂, q₄), where q₄ and q₂ count side lengths equal to 4 and 2 (whereas corner-rooted kD routing always has a unique global minimizer). Pure integer Python verification (sys only; zero floats, divisions, or asserts) cross-checks the closed formulas for cubes G_(4^(k)) (k ∈ {1, 2, 3, 4}) (compiled 1D routes are verified on the simulated grids below), 9 representative 3D–5D multisets (with exhaustive permutation sets and binomial tie counts), and 217/217 simulated 3D/4D routes (89/89 checks, dual-mode zero diff, negative control exit status 1).

Open question. General side lengths. Let G(n) be the swap count of the circuit of Lemma (in the paper) on n vertices and ρ(n) = G(n)/(n − 1). Exchanging adjacent stages of lengths a, b (order (a, b) replaced by (b, a)), with P the product of the earlier lengths, changes the swap count by P[G(b) + bG(a) − G(a) − aG(b)] = P(a − 1)(b − 1)(ρ(a) − ρ(b)). Hence an axis order is swap-optimal exactly when ρ(n_(i)) is non-increasing along it. Since G(2) = 1, G(3) = 2, G(4) = 3, the pairs (3, 2) and (4, 3) are further …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_k-dimensional-center-rooted-move-m.pdf |  | `47011221ce6285de14b5d4d2c54d26ad5ad61599c199c8e6db633f71f499d608` | [Zenodo](https://zenodo.org/records/25789014/files/Jung_2026_k-dimensional-center-rooted-move-m.pdf?download=1) |
| k-dimensional-center-rooted-move-m-reproduction-1.0.3.zip |  | `033830247e0394cbf0ddc6ce2abbead0094b123f9f86670812ac05859a3ce888` | [Zenodo](https://zenodo.org/records/25789014/files/k-dimensional-center-rooted-move-m-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq5.py` (-ISB, -ISBO): `SUMMARY passed=89 failed=0 routes=217`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25789014](https://doi.org/10.5281/zenodo.25789014) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25776052](https://doi.org/10.5281/zenodo.25776052) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25671430](https://doi.org/10.5281/zenodo.25671430) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405684](https://doi.org/10.5281/zenodo.25405684) |

## Cite

```bibtex
@misc{jung25405683,
  author = {Jung, Henry Chan},
  title = {k-Dimensional Center-Rooted Movem Routing with Exact Light-Cone Overhead and Complete Tie Classification A Technical Note on kD Center-Rooted Routing (v1.0.3)},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25789014}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

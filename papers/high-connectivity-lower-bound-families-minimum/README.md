# High-connectivity lower-bound families and minimum-degree bounds for total k-clique isolation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25838998](https://doi.org/10.5281/zenodo.25838998) · [All versions: 10.5281/zenodo.25828057](https://doi.org/10.5281/zenodo.25828057) · [Zenodo record](https://zenodo.org/records/25838998)

**Keywords:** total k-clique isolation, graph connectivity, edge connectivity, minimum degree, probabilistic method, B2AGI, Transoperability, Theory of Transoperability, ToT, total $k$-clique isolation

## Abstract

Xiao and Zhang (arXiv:2612.41321v1) characterized all connected graphs attaining the Cao–An–Wu bound ι_(t)(G, k) = 2n/(k + 2) (concurrent with Zhang, Wang, and Xu, arXiv:2612.37290v1) and posed Problem 4.2 asking for sharp upper bounds on ι_(t)(G, k) in ℓ-connected and ℓ-edge-connected graphs of order n > k + 2 (k, ℓ ≥ 2). We do not resolve Problem 4.2 sharply; instead, we construct exact lower-bound families and prove a general minimum-degree upper bound that beats 2n/(k + 2) at high minimum degree. Specifically: (1) explicit ℓ-edge-connected families (with κ = 1, m ≥ ℓ + 1) achieve ι_(t)(G, k) = 2n/(k + ℓ + 1) for k > ℓ ≥ 2 or k = ℓ = 2, and 2n/(k + 2ℓ) for 3 ≤ k ≤ ℓ; (2) for all k ≥ 3, ℓ ≥ 2, and m ≥ ℓ, explicit ℓ-vertex-connected families of order n = m(k + 2ℓ) + ℓ > ℓ achieve ι_(t)(G, k) = 2(n − ℓ)/(k + 2ℓ); (3) for k = 2 and 2-connected cycles C_(n) (n ≥ 4), ι_(t)(C_(n), 2) = 2⌊n/5⌋ + min (2, n mod 5); and (4) a probabilistic upper bound _t(G,k)≤ n·_p∈(0,1)[p(1+(1-p)^δ)+(2)/(k)(1-p)^δ+1] holds for all δ ≥ 1, strictly beats 2/(k + 2) for k ∈ {2, …, 8} (δ ≥ k + 3 for k ∈ {2, …, 6}, δ ≥ 11 for k = 7, δ ≥ 12 for k = 8), and scales as O(((/k))/()n) for δ ≥ ℓ ≫ k.

Open question. Three questions remain open: (1) whether every 2-edge-connected graph (k ≥ 3, n > k + 2) satisfies ι_(t)(G, k) ≤ 2n/(k + 3) and every 2-connected graph satisfies ι_(t)(G, k) ≤ 2n/(k + 4) + O(1); (2) constructing ℓ-vertex-connected lower-bound families for k = 2, ℓ ≥ 3; and (3) removing the ln (ℓ/k) gap for ℓ ≫ k between Ω(n/ℓ) (Theorems (in the paper)– (in the paper)) and O(((/k))/()n) (Theorem (in the paper)).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| high-connectivity-lower-bound-families-minimum-reproduction-1.0.1.zip |  | `bc2ef65be54e2dfd18a715b44d2d263909f5ad8f4e6ee80e4d788a6772c1fc8d` | [Zenodo](https://zenodo.org/records/25838998/files/high-connectivity-lower-bound-families-minimum-reproduction-1.0.1.zip?download=1) |
| Jung_2026_high-connectivity-lower-bound-families-minimum.pdf |  | `3ff5de492207d47590c961445df288d9d84f8280fe6eaae9d5c3a57ab23e2945` | [Zenodo](https://zenodo.org/records/25838998/files/Jung_2026_high-connectivity-lower-bound-families-minimum.pdf?download=1) |

## Machine check before release

- `verify_total_clique_isolation.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25838998](https://doi.org/10.5281/zenodo.25838998) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828058](https://doi.org/10.5281/zenodo.25828058) |

## Cite

```bibtex
@misc{jung25828057,
  author = {Jung, Henry Chan},
  title = {High-connectivity lower-bound families and minimum-degree bounds for total k-clique isolation},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25838998}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

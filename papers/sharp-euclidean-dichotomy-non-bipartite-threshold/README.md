# Sharp Euclidean Dichotomy and Non-Bipartite Threshold in Triangle-Free Partitions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25830375](https://doi.org/10.5281/zenodo.25830375) · [All versions: 10.5281/zenodo.25822067](https://doi.org/10.5281/zenodo.25822067) · [Zenodo record](https://zenodo.org/records/25830375)

**Keywords:** triangle-free graphs, balanced partitions, local density, Clebsch graph, Hoffman bound, extremal combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Li, Li, Wang, and Wang (arXiv:2612.40887v1, 2026), who resolved the p = ∞ balanced k-partition problem in K₃-free graphs (F_(k)(G) ≤ n²/(k(k + 1)²), Theorem 1.6), established bipartite extremality D_(k, p)^(b)(G) ≤ B_(k, p)(n) for large p ≥ p₀(k) (Theorem 1.7), sketched a k = 5 non-bipartite extremal construction (§8.3, Figure 1), and proved a multi-subset local-density bound for 1 ≤ k ≤ 6 on [(7)/(6(k+1)),(1)/(k)] (Theorem 1.4), we prove four results. (1) We evaluate the asymptotic bipartite extremal value β_(k, p) = lim B_(k, p)(n)/n²: β_k,1=(1)/(4k^2) for all k ≥ 2; β_k,2=(1)/(4k^2) if and only if k ∈ {2, 3}; a strict drop β_k,p<(1)/(4k^2) for all k ≥ 2, p > 2; and the two-sided envelope (1)/(k(k+1)^2)<β_k,p≤k^1/pk(k+1)^2 for all k ≥ 2 and finite p ≥ 1 (sharpened for k = 2 when p ≥ ln 2/ln (4/3)). (2) For the full non-bipartite graph G_(Fig1)(k, t) (k ≥ 2, t ≥ 2), we prove F_(k) = kt² for all k ≥ 5, t ≥ 2, exact defects (1, t, t + 2) for k ∈ {4, 3, 2}, and the all-shift barrier F_(k) < kt² across d_(A) ∈ [−kt, t − 3]. (3) On the uniform blow-up of the Clebsch graph srg(16, 5, 0, 2), we certify a combinatorial downward-extension barrier confining the k = 2 local-density threshold to [(83)/(240),(7)/(18)]. (4) Via Hoffman’s spectral bound on triangle-free strongly regular graphs and Alon’s (v, d, λ)-graphs, we prove a universal downward-extension barrier for every k ≥ 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-euclidean-dichotomy-non-bipartite-threshold-reproduction-1.0.1.zip |  | `6abd9eb9e241e4af65d76770fe00d8cf2b62e3c2602af21ea598bde371790acb` | [Zenodo](https://zenodo.org/records/25830375/files/sharp-euclidean-dichotomy-non-bipartite-threshold-reproduction-1.0.1.zip?download=1) |
| Jung_2026_sharp-euclidean-dichotomy-non-bipartite-threshold.pdf |  | `3c2ff2ef464121e536addb0dfe864a2e71e50c9f55fca38d60d2c5d4553a4266` | [Zenodo](https://zenodo.org/records/25830375/files/Jung_2026_sharp-euclidean-dichotomy-non-bipartite-threshold.pdf?download=1) |

## Machine check before release

- `verify_k3free_lp_nonbip_clebsch.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_k3free_lp_nonbip_clebsch.lean`: `'AlphaPkg268.t16_classic_srgs_and_clebsch_dominance' does not depend on any axioms`
- `verify_k3free_lp_nonbip_clebsch.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25830375](https://doi.org/10.5281/zenodo.25830375) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25822068](https://doi.org/10.5281/zenodo.25822068) |

## Cite

```bibtex
@misc{jung25822067,
  author = {Jung, Henry Chan},
  title = {Sharp Euclidean Dichotomy and Non-Bipartite Threshold in Triangle-Free Partitions},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25830375}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

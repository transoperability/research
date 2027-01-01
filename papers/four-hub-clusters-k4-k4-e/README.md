# Four-Hub Clusters (K4 and K4-e) under Average Equal Treatment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25829011](https://doi.org/10.5281/zenodo.25829011) · [All versions: 10.5281/zenodo.25469071](https://doi.org/10.5281/zenodo.25469071) · [Zenodo record](https://zenodo.org/records/25829011)

**Keywords:** hedonic games, strict core, average equal treatment, four-hub clusters, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish exact closed-form payoffs, stability thresholds, and proofs for four-hub dense clusters—complete cliques K₄ = {w₀, w₁, w₂, w₃} and hub-diamonds D₄ = K₄ {w₀w₃}—in Average Equal Treatment (avg-EQ) hedonic games under explicit branch discipline (each hub w_(k) carries p_(k) ≥ 1 pairwise vertex-disjoint external path branches with no inter-branch edges). First, we prove that connected coalitions suffice for strict-core stability and derive exact external-neighbor payoffs for M_(K₄) and M_(D₄). Second, we prove unconditional P₃-immunity for all K₄ hubs and D₄ spine hubs, derive the asymmetric K₄ clique-blocking threshold (Σ − 2p_(k))N ≥ 3Σ + p_(k)(Σ + 2) (reducing symmetrically to N ≥ 2p + 7, so (1, 1, 1, 1), N = 8 fails strictly at 118/5 < 24), and prove the sharp D₄ tip threshold p₀N > p₀ + 2(p₁ + p₂ + p₃) + 2. Third, we correct the star center payoff of K_(1, p₀ + 2) to (2(p₀ + 2)N − (p₀ + 2)(p₀ + 1))/(p₀ + 3) and prove a unified sharp boundary for standalone isolation: both {D₄, singletons} and {K₄, singletons} lie in SC(G) at (1, 1, 1, 1), N = 8 and are blocked by leaf absorption for every N ≥ 9. Exact rational verification confirms 16 exhaustive connected instances, 2,560 algebraic grid checks, 10,240 asymmetric K₄ threshold checks, and 6/6 negative controls with identical output under python3 -I -S -B and python3 -I -B -O.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| four-hub-clusters-k4-k4-e-reproduction-1.0.1.zip |  | `932306d8c50f2051dc07ac50b277dccb88f46a4ef07bfb79fb1fb9cfc3c8214b` | [Zenodo](https://zenodo.org/records/25829011/files/four-hub-clusters-k4-k4-e-reproduction-1.0.1.zip?download=1) |
| Jung_2026_four-hub-clusters-k4-k4-e.pdf |  | `ae92be45fe0b492d9a55089c7b3775a3cf59ce2f616c21d13b2b1e86ab8f426e` | [Zenodo](https://zenodo.org/records/25829011/files/Jung_2026_four-hub-clusters-k4-k4-e.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_k4_d4_hub_avg_eq.py` (-ISB, -ISBO): `K4_D4_HUB_AVG_EQ_PASS exhaustive=16 alg_checks=2560 asym_k4_checks=10240 negative_controls=6/6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25829011](https://doi.org/10.5281/zenodo.25829011) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469072](https://doi.org/10.5281/zenodo.25469072) |

## Cite

```bibtex
@misc{jung25469071,
  author = {Jung, Henry Chan},
  title = {Four-Hub Clusters (K4 and K4-e) under Average Equal Treatment},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25829011}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

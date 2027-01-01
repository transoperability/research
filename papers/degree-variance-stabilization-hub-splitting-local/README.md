# Degree-Variance Stabilization, Hub Splitting, and Local Invariance Rescue in Irregular Interface Clusters G(Hk, Br; I) under avg-EQ

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25466210](https://doi.org/10.5281/zenodo.25466210) · [All versions: 10.5281/zenodo.25466209](https://doi.org/10.5281/zenodo.25466209) · [Zenodo record](https://zenodo.org/records/25466210)

**Keywords:** avg-EQ, irregular bipartite interface, degree-variance stabilization, hub splitting, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

Two 16-vertex all-P₁ clusters on H₄ = C₄, B₄ = C₄ with identical interface edge count E_(I) = 8 (mean degrees d̄₁ = d̄₂ = 2) exhibit opposite stability under the average-neighborhood egalitarian (avg-EQ) hedonic game: the biregular join I(2, 2) is blocked by its 8-vertex naked core (V ∉ SC(G)), whereas redistributing those same 8 edges into the irregular profile d₂ = (4, 2, 2, 0) eliminates every blocking coalition (V ∈ SC(G)); under heavy-rim leaves, the same graph simultaneously exhibits hub splitting (σ_(rim)(v₀) > 0 at d₂(v₀) = 4 vs. σ_(rim)(v₃) = −2 < 0 at d₂(v₃) = 0, blocking at p_(v) = 65). Theorem 1 establishes the exact naked-core apex and rim payoff-gap identities for any irregular bipartite interface I ⊆ V(H_(k)) × V(B_(r)), proving the exact variance identity (1)/(k)∑_a _I,2(a) = d_1d_2 + (r)/(k)Var(d_2) (so interface degree variance stabilizes the core on average) while demonstrating how degree concentration shifts the hub-veto threshold (δ_(min): 6 → 5 at k = 12, r = 4, E_(I) = 24). Theorem 2 derives exact heavy-rim and heavy-apex local-star identities for arbitrary {d₁(a)}, {d₂(v)}, proving local H_(k)-invariance rescue whenever a single rim vertex saturates d₂(v₀) = k (flipping (4K₁, C₄) at E_(I) = 4 from −12 < 0 blocking to +72 > 0 universal H₄-invariant immunity) and characterizing intra-graph hub splitting. All 1,300 checks (1,034 Theorem 1 identity/variance/threshold checks and 266 Theorem 2, contrast, and exhaustive SC(G) checks) are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| degree-variance-stabilization-hub-splitting-local-reproduction-1.0.0.zip |  | `6d5ce38ece46039040471225f2ae9422260919ed1942f1570c3efd8b465b91a2` | [Zenodo](https://zenodo.org/records/25466210/files/degree-variance-stabilization-hub-splitting-local-reproduction-1.0.0.zip?download=1) |
| Jung_2026_degree-variance-stabilization-hub-splitting-local.pdf |  | `fe7b20a516e694fc0fd23028367d7c81cfffa1acdab63f34c8b243a9312858e3` | [Zenodo](https://zenodo.org/records/25466210/files/Jung_2026_degree-variance-stabilization-hub-splitting-local.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_irregular_avg_eq.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466210](https://doi.org/10.5281/zenodo.25466210) |

## Cite

```bibtex
@misc{jung25466209,
  author = {Jung, Henry Chan},
  title = {Degree-Variance Stabilization, Hub Splitting, and Local Invariance Rescue in Irregular Interface Clusters G(Hk, Br; I) under avg-EQ},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466210}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

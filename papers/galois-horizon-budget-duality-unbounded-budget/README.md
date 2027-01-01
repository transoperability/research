# Galois Horizon–Budget Duality and Unbounded Budget-Collapse Cliffs in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25825078](https://doi.org/10.5281/zenodo.25825078) · [All versions: 10.5281/zenodo.25623634](https://doi.org/10.5281/zenodo.25623634) · [Zenodo record](https://zenodo.org/records/25825078)

**Keywords:** weighted graph burning, Galois duality, budget-collapse cliff, layer-cake identity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In re-anchored edge-weighted graph burning, the minimum re-anchoring budget q^(*)(k) counts the fewest coordinate replacements needed in the k-prefix 𝒜(k) = (u₁, …, u_(c_(r)), z₁, …, z_(k)) so that some permutation burns G in c_(r) + k rounds. We invert this functional using the budget-constrained horizon k^(*)(q):= min {k ≥ 0: M_(π)^((q))(k) = 0}. We prove three exact structural results: (i) Unconditional Finiteness and Antitone Galois Duality, k^(*)(q) ≤ max (0, rad_(G)(U) + 1 − c_(r)) < ∞ (attained when U and π are constant at a common vertex) and q^(*)(k) ≤ q ⇔ k ≥ k^(*)(q) for all k, q ≥ 0; (ii) a Layer-Cake Area Identity equating ∑_k=k_0^k^*(0)-1q^*(k) and ∑_q=1^q^*(k_0)(k^*(q-1)-k_0); and (iii) a Sharp Unbounded Budget-Collapse Cliff Theorem disproving 1-Lipschitzness of q^(*)(k): for every m ≥ 2 and c_(r) ∈ {1, …, m} (re-splitting the spine shows c_(r) < b may be assumed without loss of generality for any single-step drop of size b ≥ 2), an explicit (3m − 2)-vertex weighted graph achieves b_(w)(G_(m)) = m, q^(*)(k) = m, and q^(*)(k + 1) = 0 (Δq^(*)(k) = m), attaining the universal upper bound q^(*)(k) − q^(*)(k + 1) ≤ b_(w)(G) ≤ m at every m ≥ 2 (while m = 1 forces |V| = 1 and q^(*)(k) = 0). Pure-integer dual-solver verification confirms all 25 Galois equivalences (k ∈ {0..4}, q ∈ {0..4}) and the area identity on a 10-vertex graph, and certifies the cliff family for m ∈ {2, 3, 4, 5, 6}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_galois-horizon-budget-duality-unbounded-budget.pdf |  | `5f586e6cdaf030503db6c8b464b5b30db442b390c3078f4606b237dc7abd863f` | [Zenodo](https://zenodo.org/records/25825078/files/Jung_2026_galois-horizon-budget-duality-unbounded-budget.pdf?download=1) |
| galois-horizon-budget-duality-unbounded-budget-reproduction-1.0.5.zip |  | `51a851bdbf8daf61a38c982bd9bbf1e0953f1d13b6d707f42689a67e2c68ef34` | [Zenodo](https://zenodo.org/records/25825078/files/galois-horizon-budget-duality-unbounded-budget-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `artifacts`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `PASS_ALL ast=(0, 0, 0, 0, 0, 0, 0) galois=25 area=6 cliffs=5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25825078](https://doi.org/10.5281/zenodo.25825078) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25696470](https://doi.org/10.5281/zenodo.25696470) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25684602](https://doi.org/10.5281/zenodo.25684602) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673264](https://doi.org/10.5281/zenodo.25673264) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626709](https://doi.org/10.5281/zenodo.25626709) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623635](https://doi.org/10.5281/zenodo.25623635) |

## Cite

```bibtex
@misc{jung25623634,
  author = {Jung, Henry Chan},
  title = {Galois Horizon–Budget Duality and Unbounded Budget-Collapse Cliffs in Weighted Graph Burning},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25825078}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Galois Horizon–Budget Duality and Unbounded Budget-Collapse Cliffs in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25626709](https://doi.org/10.5281/zenodo.25626709) · [All versions: 10.5281/zenodo.25623634](https://doi.org/10.5281/zenodo.25623634) · [Zenodo record](https://zenodo.org/records/25626709)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, Galois duality, galois horizon–budget duality

## Abstract

In re-anchored weighted graph burning, the minimum re-anchoring budget q^(*)(k) counts the fewest coordinate replacements needed in the k-prefix 𝒜(k) = (u₁, …, u_(c_(r)), z₁, …, z_(k)) so that some permutation burns G in c_(r) + k rounds. We invert this functional by introducing the budget-constrained horizon k^(*)(q):= min {k ≥ 0: M_(π)^((q))(k) = 0}. We prove three exact structural results: (i) Unconditional Finiteness and Antitone Galois Duality, k^(*)(q) ≤ max (0, rad_(G)(U) + 1 − c_(r)) < ∞ and q^(*)(k) ≤ q ⇔ k ≥ k^(*)(q) for all k, q ≥ 0; (ii) a Layer-Cake Area Identity equating ∑_k=k_0^k^*(0)-1q^*(k) and ∑_q=1^q^*(k_0)(k^*(q-1)-k_0); and (iii) an Unbounded Budget-Collapse Cliff Theorem disproving 1-Lipschitzness of q^(*)(k): for every m ≥ 3 and c_(r) ∈ {1, …, m}, an explicit (3m − 2)-vertex weighted graph achieves b_(w)(G_(m)) = m, q^(*)(k) = m, and q^(*)(k + 1) = 0 (Δq^(*)(k) = m). Pure-integer dual-solver verification confirms the Galois staircase on a 10-vertex graph and the cliff family for m ∈ {3, 4, 5, 6}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_galois-horizon-budget-duality-unbounded-budget.pdf](Jung_2026_galois-horizon-budget-duality-unbounded-budget.pdf) | 95,159 | `0e1e92aadcdd0cdf0a0e4992f7ca9320ab50ea614347ccc6a3c2aa98e719cc84` | [Zenodo](https://zenodo.org/records/25626709/files/Jung_2026_galois-horizon-budget-duality-unbounded-budget.pdf?download=1) |
| galois-horizon-budget-duality-unbounded-budget-reproduction-1.0.1.zip | 99,453 | `220ed8f674ac5bd0e4c9a05b7d896c9fe20b0a7e9e7f15185d7ddac81d5a6389` | [Zenodo](https://zenodo.org/records/25626709/files/galois-horizon-budget-duality-unbounded-budget-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `artifacts`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `PASS_ALL ast=(0, 0, 0, 0, 0, 0, 0) galois=20 area=6 cliffs=4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626709](https://doi.org/10.5281/zenodo.25626709) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623635](https://doi.org/10.5281/zenodo.25623635) |

## Cite

```bibtex
@misc{jung25623634,
  author = {Jung, Henry Chan},
  title = {Galois Horizon–Budget Duality and Unbounded Budget-Collapse Cliffs in Weighted Graph Burning},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626709}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Sharp Degree Thresholds for Symmetric Three-Column Quasi-Uniform Arrays

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25867547](https://doi.org/10.5281/zenodo.25867547) · [All versions: 10.5281/zenodo.25867546](https://doi.org/10.5281/zenodo.25867546) · [Zenodo record](https://zenodo.org/records/25867547)

**Keywords:** quasi-uniform arrays, strongly regular graphs, symplectic polar graphs, degree threshold, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For symmetric three-column quasi-uniform arrays of profile (m, d, d − k) with codimension k ≥ 1, Chen and Cheng (arXiv:2612.50986v1, submitted December 31, 2026) proved that the semigroup characterization m ∈ ℳ(d, d, d, d(d − k)) ⇔ m ∈ ⟨d, d + 1, …, d + k⟩ holds for all d ≥ (k + 1)² and all m ≥ d, and asked to determine the least threshold d₀(k) > k for which this holds and to identify values of k where (k + 1)² is sharp. We obtain four results resolving or substantially narrowing this problem. First, an explicit zero-deletion realization of (12, 8, 6) over ℤ₂ × ℤ₆ shows 12 ∉ ⟨8, 9, 10⟩ and hence establishes the exact value d₀(2) = 9 = (2 + 1)², proving sharpness at k = 2; taking t-fold tensor blow-ups yields d₀(2t) ≥ 8t + 1 for every integer t ≥ 1, and we classify the full equality locus s(d − s) = dk of Chen and Cheng’s Lemma XI.2 subject to (d/s)³ ≤ M − 1. Second, ordered triples of pairwise non-collinear vertices in rectangular Rook graphs K_(a)▫K_(b) yield ⌊(k + 1)²/4⌋ + 1 ≤ d₀(k) ≤ (k + 1)² for every integer k ≥ 5, determining the quadratic order d₀(k) = Θ(k²). Third, a cyclic ℤ₁₆ construction with three deleted difference orbits realizes (16, 11, 8), doubling the lower bound at k = 3 to 12 ≤ d₀(3) ≤ 16 (and giving d₀(3t) ≥ 11t + 1 for all t ≥ 1), while a cyclic ℤ₂₀ witness realizes (20, 14, 10). Fourth, we establish a general duality mapping strongly regular graphs srg(M, r, λ, μ) to zero-deletion symmetric arrays via non-adjacent triples and ordered triangles; applying it to the directly constructed Hoffman–Singleton graph gives d₀(7) ≥ 43, and applying it to symplectic polar graphs Sp(2t, q) gives d₀(q^(2t − 2)) ≥ q^(2t − 1) + 1 for every prime power q ≥ 2 and integer t ≥ 2. Classical strongly regular graphs, Rook graphs, and symplectic geometries are known prior art; the specific translation to symmetric quasi-uniform arrays and the resulting threshold bounds were not found in a limited search.

Open question. Exact values and sharpness for k ≥ 3. We have 12 ≤ d₀(3) ≤ 16 and 17 ≤ d₀(4) ≤ 25. Does there exist a realization of (M, 15, 12) with 19 ≤ M ≤ 29 (forcing d₀(3) = 16), or does Theorem (in the paper)(c) admit a sharper upper bound than (k + 1)² for k ≥ 3?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-degree-thresholds-symmetric-three-column-reproduction-1.0.1.zip | 134,132 | `df7cb683726af30cd2469289f56e87978d79bc3601d9c8842b72b0fe2c671bad` | [Zenodo](https://zenodo.org/records/25867547/files/sharp-degree-thresholds-symmetric-three-column-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_sharp-degree-thresholds-symmetric-three-column.pdf](Jung_2026_sharp-degree-thresholds-symmetric-three-column.pdf) | 114,801 | `e1495228e94563b660fd0c8257abeb7be4354f1d308572954bce95d8801fbd89` | [Zenodo](https://zenodo.org/records/25867547/files/Jung_2026_sharp-degree-thresholds-symmetric-three-column.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_quasi_uniform_bounds.c`, `verify_quasi_uniform_bounds.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_quasi_uniform_bounds.c` (-O0, -O3): `ALL_CHECKS_PASSED CHEN_CHENG_2612_50986_QUASI_UNIFORM`
- `verify_quasi_uniform_bounds.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED CHEN_CHENG_2612_50986_QUASI_UNIFORM`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25867547](https://doi.org/10.5281/zenodo.25867547) |

## Cite

```bibtex
@misc{jung25867546,
  author = {Jung, Henry Chan},
  title = {Sharp Degree Thresholds for Symmetric Three-Column Quasi-Uniform Arrays},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25867547}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

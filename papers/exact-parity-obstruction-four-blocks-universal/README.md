# Exact Parity Obstruction in Four Blocks and Universal Open Realizability for All k >= 5 Blocks on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25467168](https://doi.org/10.5281/zenodo.25467168) · [All versions: 10.5281/zenodo.25467167](https://doi.org/10.5281/zenodo.25467167) · [Zenodo record](https://zenodo.org/records/25467168)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact parity obstruction, four blocks, universal open realizability

## Abstract

Does the rich arithmetic obstruction landscape of block-symmetric open realizability on the rank-3 Lorentz cut-cone boundary persist when the number of negative blocks increases? We prove that it collapses almost completely at four blocks and vanishes identically for five or more blocks. Specifically, let k ≥ 4 and let (p₁; p₂, …, p_(k)) ∈ ℤ_(≥ 2)^(k) be a (1, k − 1)-block partition ordered with p₂ ≥ p₃ ≥ … ≥ p_(k) ≥ 2. For k = 4, we prove that (p₁; p₂, p₃, p₄) is openly realizable if and only if (p₁; p₂, p₃, p₄) ∉ {(2; 2a + 1, 2, 2): a ∈ ℤ_(≥ 1)}; in particular, every four-block partition with p₁ ≥ 3 is openly realizable, and at p₁ = 2 the entire obstruction locus is the single odd-parity ray (2; 2a + 1, 2, 2). For every k ≥ 5 and every (p₁; p₂, …, p_(k)) ∈ ℤ_(≥ 2)^(k) (including p₁ = 2), we prove that (p₁; p₂, …, p_(k)) is universally openly realizable with zero obstructions. The proof introduces a Universal Multi-Block Splitting Theorem that lifts a three-block partition (p₁; b, P) with P = ∑_j=3^k p_j ≥ 5 directly to all k blocks simultaneously via an exact inductive determinant construction, paired with Universal Divisor Monotonicity and closed-form rational witness families at p₁ ∈ {2, 4} and every odd prime p ≥ 3. Together with the rank-3 classification, this completes the (1, k − 1)-block open-realizability problem across all dimensions k ≥ 3 and all block sizes p₁, …, p_(k) ≥ 2. All algebraic identities and 1,555 exact rational witnesses are independently certified by a standalone standard-library verifier using pure rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-parity-obstruction-four-blocks-universal-reproduction-1.0.0.zip |  | `d5f0956e938fc055872e48eec596ae841cf2a8260d5daff17500f34340c4f755` | [Zenodo](https://zenodo.org/records/25467168/files/exact-parity-obstruction-four-blocks-universal-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-parity-obstruction-four-blocks-universal.pdf |  | `a8726db69796d52a1e028a1b9e80ab546746ff02ff364bb3667e6eaea8f2054b` | [Zenodo](https://zenodo.org/records/25467168/files/Jung_2026_exact-parity-obstruction-four-blocks-universal.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_kblock_classification.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kblock_classification.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: parity_obstruction=6 p1eq2_k4=281 p1eq4_odd22=25 multiblock_split=300 p1eq2_kge5=60 odd_prime_222=10 `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467168](https://doi.org/10.5281/zenodo.25467168) |

## Cite

```bibtex
@misc{jung25467167,
  author = {Jung, Henry Chan},
  title = {Exact Parity Obstruction in Four Blocks and Universal Open Realizability for All k >= 5 Blocks on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467168}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

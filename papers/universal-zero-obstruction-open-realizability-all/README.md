# Universal Zero-Obstruction Open Realizability for All Multi-Positive (r, s)-Block Partitions on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25467480](https://doi.org/10.5281/zenodo.25467480) · [All versions: 10.5281/zenodo.25467479](https://doi.org/10.5281/zenodo.25467479) · [Zenodo record](https://zenodo.org/records/25467480)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, cut cone, Lorentz boundary, open realizability, $(r, s)$-block partitions, two-star block-diagonal decomposition, exact rational certification

## Abstract

Prior work in this lineage completely classified block-symmetric open realizability on the boundary of the cut cone for all (1, k − 1)-block partitions (k ≥ 3): rank 3 exhibits a rich four-phase arithmetic hierarchy, four blocks (k = 4) collapse to the single odd-parity ray (2; 2a + 1, 2, 2), and five or more blocks (k ≥ 5) are universally obstruction-free. A fundamental structural question remained open: do new multi-positive arithmetic obstructions emerge when both sides contain at least two blocks (r ≥ 2 positive blocks and s ≥ 2 negative blocks)? We prove that the answer is unconditionally no: every (r, s)-block partition (p₁, …, p_(r); q₁, …, q_(s)) ∈ ℤ_(≥ 2)^(r + s) with r ≥ 2 and s ≥ 2 is openly realizable, with zero obstructions across all dimensions and all block sizes. The proof rests on two elementary, exact-determinant engines. First, the Two-Star Block-Diagonal Theorem partitions the r + s blocks into two disjoint stars (p₁, …, p_(r − 1); q_(s)) and (p_(r); q₁, …, q_(s − 1)) whose cut-orbit matrix decouples into diag(A_(Star 1), A_(Star 2)) with an exact closed-form nonzero determinant whenever (r ≥ 3 or max p_(i) ≥ 4) and (s ≥ 3 or max q_(j) ≥ 4). Second, up to sign reversal, the remaining boundary reduces to the three two-block positive pairs (p₁, p₂) ∈ {(2, 2), (3, 2), (3, 3)} against arbitrary s ≥ 2 negative blocks, all resolved uniformly by the Anchor-Star Engine via small coin weights v_(j) ∈ {1, 2, 3} and closed-form monomial determinants. Combined with the (1, k − 1)-block classifications, this completes the grand unified classification of block-symmetric open realizability across every signature (r, s) with r, s ≥ 1 and r + s ≥ 3. All closed-form determinant identities and 1,433 explicit multi-block witnesses are independently certified by a standalone pure-rational standard-library verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-zero-obstruction-open-realizability-all.pdf |  | `1c0243fe0cfbbc212074497e95356ee47ddd178fa76911670f8a21bb1f9226f6` | [Zenodo](https://zenodo.org/records/25467480/files/Jung_2026_universal-zero-obstruction-open-realizability-all.pdf?download=1) |
| universal-zero-obstruction-open-realizability-all-reproduction-1.0.0.zip |  | `20a551bf71a893ec74a912c256662cc7aa5c6d89d8cd3c2f65e0f95ddab7c844` | [Zenodo](https://zenodo.org/records/25467480/files/universal-zero-obstruction-open-realizability-all-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_rsblock_classification.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_rsblock_classification.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: star22=325 star32=240 star33=210 star_hi=189 anc22=157 anc32=155 anc33=157 total=1433`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467480](https://doi.org/10.5281/zenodo.25467480) |

## Cite

```bibtex
@misc{jung25467479,
  author = {Jung, Henry Chan},
  title = {Universal Zero-Obstruction Open Realizability for All Multi-Positive (r, s)-Block Partitions on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467480}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

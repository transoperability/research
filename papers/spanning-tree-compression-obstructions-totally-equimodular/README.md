# Spanning-Tree Compression and Obstructions for Totally Equimodular Matrices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25845342](https://doi.org/10.5281/zenodo.25845342) · [All versions: 10.5281/zenodo.25819936](https://doi.org/10.5281/zenodo.25819936) · [Zenodo record](https://zenodo.org/records/25845342)

**Keywords:** totally equimodular matrices, excluded minor, U25, Hadamard matrices, dyadic matrices, B2AGI, Transoperability, Theory of Transoperability, ToT, $U_2, 5$

## Abstract

Building on Roland Grappe and Mathieu Vallée’s excluded-minor characterization of totally equimodular (TE) matrices over 𝔽₅ (arXiv:2612.40926v1), we study a co-support spanning-tree summand compression ℳ_(≥ 3)(A) = ⨁_({i, j} ∈ E_(≥ 3)(A))M₅(H_(ij)), which has |E_(≥ 3)(A)| ≤ ∑_(w_(r) ≥ 3)(w_(r) − 1) direct summands instead of C(n, 2), and prove that ℳ_(≥ 3)(A) is U_(2, 5)-free whenever A is TE. Whether the converse holds is left open (general TE recognition remains conditional on the (𝔽₅, U_(2, 5)) Minor-Recognition Conjecture). We also prove that every {0, ±1} matrix with at most two nonzero entries per row—including all graph edge-vertex incidence matrices (rows indexed by edges, columns by vertices; Chervet, Grappe, Lacroix, Pisanu, and Wolfler Calvo, 2023)—is TE. We analyze the obstructions ruling out fields of order less than 5: over 𝔽₂ and 𝔽₃ the matroid U_(2, 5) is not representable (|PG(1, 3)| = 4 < 5), and over 𝔽₄ characteristic-2 collapse leaves the non-TE witness A_(bad) without a U_(2, 5)-minor in any of its three pair summands. We present a vertex-disjoint pair non-mergeability witness on a 2-row totally unimodular matrix, classify all existing Hadamard matrices that are TE (precisely orders n ∈ {1, 2, 4}), and record explicit determinant witnesses inside Grappe and Vallée’s strict chain TU ⊊ TE ⊊ Dyadic. All finite checks—including direct maximal-minor certification of H₄, M₃, and A_(bad), and exhaustive verification over all 729 matrices of size 2 × 3 over {0, ±1}—are reproduced exactly by a standalone pure-Python verifier with zero external dependencies.

Open question. (1) Sufficiency of spanning-tree compression (continuing Grappe and Vallée [cited in the paper]): if ℳ_(≥ 3)(A) is U_(2, 5)-free over 𝔽₅, must A be totally equimodular, and does the answer depend on the choice of spanning trees T_(r)? (2) Maximum determinant d_(TE)(n) = 2^(e(n)) among n × n {0, ±1} TE matrices for n ≥ 5 (since no existing Hadamard matrix of order n ≥ 8 is TE). (3) Weight-3 boundary: does Pisanu’s minimally non-TE list [cited in the paper] immediately yield Proposition (in the … Start here. Run python3 -I -S -B -W error verify_totally_equimodular.py to reproduce all checks (T1–T5) and extend the T1 scan to 3 × 4 matrices with distinct rows under star and path trees.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| spanning-tree-compression-obstructions-totally-equimodular-reproduction-1.0.3.zip |  | `2069d74997f78064dd6b3b4dc803ccee56a4e55e815f39a46bee8972838d210a` | [Zenodo](https://zenodo.org/records/25845342/files/spanning-tree-compression-obstructions-totally-equimodular-reproduction-1.0.3.zip?download=1) |
| Jung_2026_spanning-tree-compression-obstructions-totally-equimodular.pdf |  | `1ab12a10d8da3ce25746386a2e77db689897f8c5be771fe0306eb1417eae5358` | [Zenodo](https://zenodo.org/records/25845342/files/Jung_2026_spanning-tree-compression-obstructions-totally-equimodular.pdf?download=1) |

## Machine check before release

- `verify_totally_equimodular.py` (-ISB, -ISBO): `ALL_CHECKS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25845342](https://doi.org/10.5281/zenodo.25845342) |
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25832732](https://doi.org/10.5281/zenodo.25832732) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25830287](https://doi.org/10.5281/zenodo.25830287) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25819937](https://doi.org/10.5281/zenodo.25819937) |

## Cite

```bibtex
@misc{jung25819936,
  author = {Jung, Henry Chan},
  title = {Spanning-Tree Compression and Obstructions for Totally Equimodular Matrices},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25845342}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

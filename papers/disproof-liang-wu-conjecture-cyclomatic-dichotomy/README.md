# Disproof of the Liang–Wu Conjecture and a Cyclomatic Criterion for Path Isolation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2027-01-02 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25875917](https://doi.org/10.5281/zenodo.25875917) · [All versions: 10.5281/zenodo.25852871](https://doi.org/10.5281/zenodo.25852871) · [Zenodo record](https://zenodo.org/records/25875917)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, path isolation, graph isolation number, Liang--Wu conjecture, cubic graphs of large girth, cyclomatic number, unicyclic graphs

## Abstract

The P_(k)-isolation number ι(G, P_(k)) of a graph G is the minimum size of a vertex subset S ⊆ V(G) such that G − N[S] contains no k-vertex path P_(k). Liang and Wu (2026) proved that every connected graph G ≆ C_(k + 3) of size m (and G ≆ P₅ at k = 5) satisfies (G, P_k) ≤ (2m)/(k+4) for k ∈ {5, 6, 7}, and conjectured the same bound for all k ≥ 8; Shreif settled k = 8, leaving k ≥ 9 open. We disprove the conjecture for every k ≥ 26 and give a cyclomatic criterion under which it holds. On any connected d-regular graph (d ≥ 3) of girth g ≥ k, every P_(k)-isolating set is a neighborhood feedback vertex set, forcing d(d² − d − 1)ι(G, P_(k)) ≥ (d − 2)m + d, uniquely maximized at d = 3 as 15 ι(G, P_(k)) ≥ m + 3 (). By the Erdős–Sachs theorem, every k ≥ 26 admits cubic counterexamples refuting every O(m/k) law and giving 1/15 ≤ liminf_(k → ∞)sup_(G)ι(G, P_(k))/m ≤ limsup_(k → ∞)sup_(G)ι(G, P_(k))/m ≤ 1/6 via Shreif’s k = 8 theorem. Conversely, for every k ≥ 6, we establish the Liang–Wu bound for all trees, all connected unicyclic graphs G ≆ C_(k + 3), and all connected graphs satisfying β ≤ (m)/(k+4) - (1)/(k-4), where β = m − n + 1 (Theorems–).

Open question. Exact failure threshold k^(*). Since (in the paper) holds for k ∈ {5, 6, 7, 8} [cited in the paper] and fails for all k ≥ 26 (Theorem (in the paper)), what is the smallest integer k^(*) ∈ {9, …, 26} for which a connected graph G ≆ C_(k^(*) + 3) violates (G, P_k^*) ≤ (2m)/(k^*+4)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| disproof-liang-wu-conjecture-cyclomatic-dichotomy-reproduction-1.0.6.zip | 147,898 | `37286ad9877a457007e2ebb2b09151ff57733633fa09af0b1ca0f3ea20dea4e1` | [Zenodo](https://zenodo.org/records/25875917/files/disproof-liang-wu-conjecture-cyclomatic-dichotomy-reproduction-1.0.6.zip?download=1) |
| [Jung_2026_disproof-liang-wu-conjecture-cyclomatic-dichotomy.pdf](Jung_2026_disproof-liang-wu-conjecture-cyclomatic-dichotomy.pdf) | 126,664 | `016b7665e6027235bcc6d5c0adaa2d4e5c6470cd4cd3f365fa87417e36ffcc77` | [Zenodo](https://zenodo.org/records/25875917/files/Jung_2026_disproof-liang-wu-conjecture-cyclomatic-dichotomy.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_pk_isolation_sharp_bounds.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_pk_isolation_sharp_bounds.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_PK_ISOLATION_SHARP_BOUNDS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2027-01-02 | [10.5281/zenodo.25875917](https://doi.org/10.5281/zenodo.25875917) |
| 1.0.5 | 2027-01-01 | [10.5281/zenodo.25865610](https://doi.org/10.5281/zenodo.25865610) |
| 1.0.4 | 2027-01-01 | [10.5281/zenodo.25859142](https://doi.org/10.5281/zenodo.25859142) |
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25858024](https://doi.org/10.5281/zenodo.25858024) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25856505](https://doi.org/10.5281/zenodo.25856505) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25855387](https://doi.org/10.5281/zenodo.25855387) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25852872](https://doi.org/10.5281/zenodo.25852872) |

## Cite

```bibtex
@misc{jung25852871,
  author = {Jung, Henry Chan},
  title = {Disproof of the Liang–Wu Conjecture and a Cyclomatic Criterion for Path Isolation},
  year = {2027},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25875917}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

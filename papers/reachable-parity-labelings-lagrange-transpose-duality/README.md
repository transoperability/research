# Reachable Parity Labelings, Lagrange Transpose Duality, and Non-Locality of (n, d, J(P)) in Area–Bounce Involution Constructions on Dyck Paths

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25608583](https://doi.org/10.5281/zenodo.25608583) · [All versions: 10.5281/zenodo.25579509](https://doi.org/10.5281/zenodo.25579509) · [Zenodo record](https://zenodo.org/records/25608583)

**Keywords:** Dyck paths, area-bounce symmetry, q, t-Catalan polynomials, Lagrange inversion, F2 elimination, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Einar Steingrímsson (arXiv:2612.37690v1, math.CO, 14 pp.) proposed a parity-based labeling procedure intended to yield an involution exchanging area and bounce on Dyck paths of semilength n. The paper proves its mechanism conditional on a label-set equality (Conjecture 1, p. 5), verifies it for n ≤ 14, announces a companion paper with a proposed proof, and poses three open questions (pp. 11–12): (Q1) how many distinct involutions arise by varying the path order within each class, (Q2) whether the assigned label λ(P) can be computed from P alone, and (Q3) whether a canonical path order can be read directly from individual paths. In this note we make four contributions (with no prior result found in the arXiv and Zenodo sources searched), keeping every result strictly within its proved or verified scope. First, we recast Steingrímsson’s parity assignment over 𝔽₂ as greedy elimination over row permutations: a path-to-label bijection is reachable by reordering rows of an invertible matrix C ∈ GL_(m)(𝔽₂) if and only if it is the pivot assignment of greedy 𝔽₂ elimination in some row order (which always succeeds, the rows being independent); the classical leading-principal-minor criterion characterizes the special case where the pivots are forced to appear in column order 1, …, m. Counting reachable assignments class by class yields the exact Q1 counts for n ≤ 7 (rising from 1 for n ≤ 4 to 8 at n = 5,196,608 at n = 6, and the 52-digit count 1222733579296920738150424577085171966777753600000000 at n = 7); no closed formula in n is claimed. Second, noting that over 𝔽₂ the permanent equals the determinant (so the determinant form of J(X) is a reformulation), we prove the transpose duality J(X^(T)) = Φ(J(X)) under the compositional involution Φ of the parity series, showing that the label-set half of Conjecture 1 reduces to the open span law Φ(V(A, B)) = V(B, A). Third, we prove over GL_(m)(𝔽₂) that every invertible matrix admits an odd number of support-respecting label maps, that the count of reachable maps is either 1 or even, and that there exists a class-level path order eliminating all alien labels (λ(P) ∉ J(P)). Because this order depends on the entire class rather than on a single path P, it addresses a different question from Q3 and does not resolve Q3. Fourth, we exhibit an explicit n = 5 witness showing that λ(P) is not determined by the triple (n, d, J(P)) alone; this rules out one local rule without resolving Q2 in the negative. Dual-mode exact verification in pure Python and C99 matches bit-for-bit (TOTAL_FNV1A_64=bb110d558bcf344c) through n = 6, an independent enumerator extends checks through n = 7, and the accompanying Lean 4 source contains 12 theorems (source-inspected only; no Lean binary was available in our verification sandbox).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_reachable-parity-labelings-lagrange-transpose-duality.pdf |  | `9d661592297344100ef42c4986f54e4268839290817594ef5c1b969bd5593395` | [Zenodo](https://zenodo.org/records/25608583/files/Jung_2026_reachable-parity-labelings-lagrange-transpose-duality.pdf?download=1) |
| reachable-parity-labelings-lagrange-transpose-duality-reproduction-1.0.1.zip |  | `4701b226c755a2c8ab96b0593329a9595b861d54cd42cb4f06fbcbdc821d72c6` | [Zenodo](https://zenodo.org/records/25608583/files/reachable-parity-labelings-lagrange-transpose-duality-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_area_bounce_lagrange_lu_parity.c` (-O0, -O3): `TOTAL_FNV1A_64=bb110d558bcf344c`
- `verify_area_bounce_lagrange_lu_parity.lean`: `'SteingrimssonLagrangeLU.thm12_n6_exact_involution_count_196608' does not depend on any axioms`
- `check_independent_area_bounce_parity_labels.py` (-ISB, -ISBO): `ALL_OK`
- `verify_area_bounce_lagrange_lu_parity.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=bb110d558bcf344c`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25608583](https://doi.org/10.5281/zenodo.25608583) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579510](https://doi.org/10.5281/zenodo.25579510) |

## Cite

```bibtex
@misc{jung25579509,
  author = {Jung, Henry Chan},
  title = {Reachable Parity Labelings, Lagrange Transpose Duality, and Non-Locality of (n, d, J(P)) in Area–Bounce Involution Constructions on Dyck Paths},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25608583}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

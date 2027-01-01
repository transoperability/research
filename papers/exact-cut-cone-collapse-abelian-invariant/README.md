# Exact Cut-Cone Collapse for Abelian-Invariant Zonoids via the ℓ1-Conjugation Embedding

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25862878](https://doi.org/10.5281/zenodo.25862878) · [All versions: 10.5281/zenodo.25634919](https://doi.org/10.5281/zenodo.25634919) · [Zenodo record](https://zenodo.org/records/25862878)

**Keywords:** zonoid, cut cone, hypermetric cone, metric cone, Lorentzian cone, abelian group invariance, l1-embedding, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Given a centrally symmetric zonoid Z ⊂ ℝ^(n), its coordinate 2-projection area matrix P(Z) is a nonnegative symmetric n × n matrix with zero diagonal. Without symmetry, diagonal coordinate rescalings Z ↦ DZ act by congruence P(DZ) = DP(Z)D, and the closure Z_n^full has no known polyhedral characterization already in dimension five. We show that under the regular permutation action of any finite abelian group G of order n ≥ 3, the entire nonlinear geometry collapses directly to the G-invariant cut cone: Z_n^G,full = CUT_n^G. The upper inclusion follows from an explicit ℓ₁-distance realization Φ: G → (ℝ^(G × G), ∥ ⋅ ∥₁), Φ(g):= S_(g)AS_(g)⁻¹ with A_(x, y) = u_(x)v_(−y), whose ℓ₁-distances reproduce the G-averaged determinant kernel F_(h − g)(u, v) = ∥[A, S_(h − g)]∥₁. The reverse inclusion is proved by a G-equivariant, full-dimensional cut-lift construction with an explicit quantitative error bound. Second, using commutator subadditivity [A, S_(a + b)] = [A, S_(a)]S_(b) + S_(a)[A, S_(b)], we prove an exact quantitative self-pairing defect bound for every finite abelian group G and every a ∈ G, and show that whenever ord (a) = m ≥ 3, equality P_(0, 2a)(Z) = 2P_(0, a)(Z) forces the generating measure into a linear subspace of dimension n/m < n; consequently, no G-invariant zonoid with dim (Z) > n/m (in particular, no full-dimensional G-invariant zonoid, and no non-degenerate ℤ_(n)-invariant zonoid when a is a generator and n ≥ 4) attains this boundary facet. In particular, non-degenerate C₅-invariant zonoids realize strictly the open interval (1/2, 2) rather than its closure [1/2, 2] = CUT₅^(C₅) ⊊ ℒor₅^(+, C₅) = [φ⁻², φ²]. Third, we establish explicit separations between CUT_(n)^(G), MET_(n)^(G) ∩ ℒor_(n)^(+, G), and ℒor_(n)^(+, G) via exact integer circulants on ℤ₇—namely Circ₇(0, 5, 2, 3, 3, 2, 5) and Circ₇(0, 10, 5, 6, 6, 5, 10)—and construct an explicit 26-generator full-dimensional (S₃ × S₄)-invariant 7-dimensional zonotope whose projection matrix lies in int (MET₇) HYP₇, showing that unscaled cut-cone collapse fails without transitivity already for two-orbit actions. All finite-group conjugation identities, defect and non-attainment witnesses, cut-lift rates, inertia certificates, and separation witnesses are independently verified in exact rational arithmetic.

Open question. Non-symmetric five-dimensional characterization. Let 𝒟CUT₅:= {DCD: C ∈ CUT₅, D ≻ 0 diagonal} be the cone of positive diagonal congruences of 5-point cut semimetrics (a proper subcone of 𝒟MET₅, since CUT₅ = HYP₅ ⊊ MET₅ [cited in the paper]). Where does Z_5^full sit between 𝒟CUT₅ and 𝒟MET₅ without any symmetry hypothesis? In particular, does Z_5^full = DCUT_5 hold, or can a positive diagonal congruence of an extreme ray in MET₅ CUT₅ be realized by a 5-dimensional zonoid?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-cut-cone-collapse-abelian-invariant.pdf](Jung_2026_exact-cut-cone-collapse-abelian-invariant.pdf) | 180,826 | `fa6d4a989bf9447027c5fc7ce5b4de82a449b83731b110b6f29c6ff19e003d19` | [Zenodo](https://zenodo.org/records/25862878/files/Jung_2026_exact-cut-cone-collapse-abelian-invariant.pdf?download=1) |
| exact-cut-cone-collapse-abelian-invariant-reproduction-1.0.3.zip | 209,534 | `b23094f1f13ece0083853d9c3c101429ad2c2e961f4752fdbb5472a4dbd2350e` | [Zenodo](https://zenodo.org/records/25862878/files/exact-cut-cone-collapse-abelian-invariant-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `abelian_zonoid_cut_1.0.3.tex`, `verify_abelian_zonoid_cut.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_abelian_zonoid_cut.py` (-ISB, -ISBO): `ALL CHECKS PASSED (ZERO FLOATS, EXACT RATIONAL ARITHMETIC).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25862878](https://doi.org/10.5281/zenodo.25862878) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25655151](https://doi.org/10.5281/zenodo.25655151) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25634920](https://doi.org/10.5281/zenodo.25634920) |

## Cite

```bibtex
@misc{jung25634919,
  author = {Jung, Henry Chan},
  title = {Exact Cut-Cone Collapse for Abelian-Invariant Zonoids via the ℓ1-Conjugation Embedding},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25862878}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

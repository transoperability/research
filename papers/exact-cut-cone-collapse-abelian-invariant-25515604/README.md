# Exact Cut-Cone Collapse for Abelian-Invariant Zonoids via the ℓ1-Conjugation Embedding

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25665982](https://doi.org/10.5281/zenodo.25665982) · [All versions: 10.5281/zenodo.25515604](https://doi.org/10.5281/zenodo.25515604) · [Zenodo record](https://zenodo.org/records/25665982)

**Keywords:** zonoids, cut cone, hypermetric cone, Lorentzian cone, abelian group invariance, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Given a centrally symmetric zonoid Z ⊂ ℝ^(n), its coordinate 2-projection area matrix P(Z) is a nonnegative symmetric n × n matrix with zero diagonal that always belongs to the Lorentzian cone ℒor_(n)⁺. Without symmetry, the closure Z_n^full of such matrices resists simple polyhedral characterization already in dimension five. We show that under the regular permutation action of any finite abelian group G of order n ≥ 3, the entire nonlinear geometry collapses to the G-invariant cut cone: Z_n^G,full = CUT_n^G. The upper inclusion follows from an explicit ℓ₁-distance realization of the G-averaged determinant kernel F_(h − g)(u, v) = ∥[A, S_(h − g)]∥₁ via matrix conjugation Φ: G → (ℝ^(G × G), ∥ ⋅ ∥₁), Φ(g):= S_(g)AS_(g)⁻¹ with A_(x, y) = u_(x)v_(−y). The reverse inclusion is proved by a G-equivariant, full-dimensional cut-lift construction. Second, using commutator subadditivity [A, S_(a + b)] = [A, S_(a)]S_(b) + S_(a)[A, S_(b)], we prove an exact quantitative self-pairing defect bound showing that for every cyclic group ℤ_(n) (n ≥ 4, odd or even) and every generator a ∈ (ℤ/nℤ)^(×), no non-degenerate ℤ_(n)-invariant zonoid attains the boundary facet P_(0, 2a)(Z) = 2P_(0, a)(Z). In particular, C₅-invariant zonoids realize strictly the open interval (1/2, 2) rather than its closure [1/2, 2] = CUT₅^(C₅) ⊊ ℒor₅^(+, C₅) = [φ⁻², φ²]. Third, we establish sharp separations between CUT_(n)^(G), MET_(n)^(G) ∩ ℒor_(n)^(+, G), and ℒor_(n)^(+, G) via exact integer circulants on ℤ₇—namely Circ₇(0, 5, 2, 3, 3, 2, 5) and Circ₇(0, 10, 5, 6, 6, 5, 10)—and construct an explicit 26-generator full-dimensional (S₃ × S₄)-invariant 7-dimensional zonotope whose projection matrix lies in int (MET₇) HYP₇, showing that the collapse fails without transitivity already for two-orbit actions. All algebraic identities, cut decompositions, inertia certificates, and separation witnesses are verified in exact rational arithmetic.

Open question. Non-abelian transitive groups. Lemma (in the paper) uses commutativity of G crucially in the substitution x + h = k + (h − g) and −y − g = ℓ + (h − g). For a non-abelian regular permutation group G—starting with S₃ on 6 coordinates or Q₈ on 8 coordinates—does Z_n^G,full = CUT_n^G still hold, or does non-commutativity allow a G-invariant zonoid to escape CUT_(n)^(G)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-cut-cone-collapse-abelian-invariant.pdf |  | `1047154e947bf706c76d8f7abf8c149b8b64b2e9ff3c325af892c71c9c6b92be` | [Zenodo](https://zenodo.org/records/25665982/files/Jung_2026_exact-cut-cone-collapse-abelian-invariant.pdf?download=1) |
| exact-cut-cone-collapse-abelian-invariant-reproduction-1.0.1.zip |  | `63dd02d7641c21907dcd2ae389b21b9c033b92f8f1196b1222fea58a0f4b9823` | [Zenodo](https://zenodo.org/records/25665982/files/exact-cut-cone-collapse-abelian-invariant-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `abelian_zonoid_cut_1.0.0.tex`, `verify_abelian_zonoid_cut.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_abelian_zonoid_cut.py` (-ISB, -ISBO): `ALL CHECKS PASSED (ZERO FLOATS, EXACT RATIONAL ARITHMETIC).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25665982](https://doi.org/10.5281/zenodo.25665982) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25515605](https://doi.org/10.5281/zenodo.25515605) |

## Cite

```bibtex
@misc{jung25515604,
  author = {Jung, Henry Chan},
  title = {Exact Cut-Cone Collapse for Abelian-Invariant Zonoids via the ℓ1-Conjugation Embedding},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25665982}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

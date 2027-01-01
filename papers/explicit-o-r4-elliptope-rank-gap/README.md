# Elliptope rank-gap instances: M(r)=Theta(r2) and SDP sharpness up to Delta=O(n1/3)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25865082](https://doi.org/10.5281/zenodo.25865082) · [All versions: 10.5281/zenodo.25828086](https://doi.org/10.5281/zenodo.25828086) · [Zenodo record](https://zenodo.org/records/25865082)

**Keywords:** semidefinite programming, Grothendieck inequality, elliptope, BCH codes, Rademacher chaos, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Liu, Ma, and Zhang embed Briët–de Oliveira Filho–Vallentin elliptope rank-gap instances of dimension M(r) (with relative gap ≥ c₀/r for r ≥ r₀) into n-dimensional semidefinite programs under n ≥ Δ^(′)M(Δ^(′)) and (Δ + 1)M(r) ≤ n for some r ≥ Δ^(′) = max {r₀, Δ + 1}, noting that M(r) = O(r^(α)) supports sharpness up to Δ ≤ O(n^(1/(α + 1))). We supply complete definitions, an explicit general-r weighted two-orbit family of size m_(r) = 2r + min (2^(2r − 1), q⁴) ≤ 256r⁴ + 2r ≤ 258r⁴ (with multiplicities allowed on the BCH branch), an exact orthogonal-projector duality lemma (val_(m)(WAW) = 1/d), and a general-r BCH-bound proof establishing even-8-wise independence for every r ≥ 1 (including d = 15, t = 4; the bundled verifier additionally checks (d, k) = (8, 8), (10, 8), (7, 6) and checks up to k = 4 at d = 15). In addition, we prove: (1) an exact fourth-moment identity for degree-2 Rademacher chaos S = ∑_(i < j)b_(ij)ε_(i)ε_(j) with s = ∑_(i < j)b_(ij)² and full coefficient derivation, specializing on K_(d) to 15s² − 𝔼[S⁴] = d(d − 1)(12d − 17) (kurtosis → 15); (2) exact full-hypercube two-orbit 2-design certificates for r = 1, 2, 3 (m = 4, 12, 38; for r = 2, 3 the finite certificate covers only the 2-design identity; the rank gap is), together with the exact r = 1 rank-1 optimum (1832+240√(2))/4624 = (229+30√(2))/578 ≈ 0.46960 < 1/2 and the K₃ value 8; and (3) exact arithmetic checks for the inequality at η ≤ 1/(138r) and a diagonal point of the weighted trace relaxation T_(w) = {∑_(i)w_(i)Z_(ii) = 1}. Finally, explicit root-system instances of size 4r² have relative rank-r gap at least 1/(36r), so M(r) = Θ(r²) and the sharpness result of holds up to Δ = O(n^(1/3)); the dual-BCH family of size m_(r) has relative gap at least 1/(612r).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| explicit-o-r4-elliptope-rank-gap-reproduction-1.0.2.zip | 171,479 | `e1e8cf3e364e398a4d1974a2f5b438601ace602674acb9dc26b169c62dbe288c` | [Zenodo](https://zenodo.org/records/25865082/files/explicit-o-r4-elliptope-rank-gap-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_explicit-o-r4-elliptope-rank-gap.pdf](Jung_2026_explicit-o-r4-elliptope-rank-gap.pdf) | 146,106 | `72de11f0c8461586ec224b77853d48f4528c61b8fd417bb7fca97f5a9573781b` | [Zenodo](https://zenodo.org/records/25865082/files/Jung_2026_explicit-o-r4-elliptope-rank-gap.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verify_liu_ma_zhang_2612_40367.c`, `verify_liu_ma_zhang_2612_40367.lean`, `verify_liu_ma_zhang_2612_40367.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_liu_ma_zhang_2612_40367.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_liu_ma_zhang_2612_40367.lean`: `'LiuMaZhang261240367.thm16_sqrt_deviation_algebraic_identity' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_liu_ma_zhang_2612_40367.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25865082](https://doi.org/10.5281/zenodo.25865082) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25841081](https://doi.org/10.5281/zenodo.25841081) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828087](https://doi.org/10.5281/zenodo.25828087) |

## Cite

```bibtex
@misc{jung25828086,
  author = {Jung, Henry Chan},
  title = {Elliptope rank-gap instances: M(r)=Theta(r2) and SDP sharpness up to Delta=O(n1/3)},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25865082}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

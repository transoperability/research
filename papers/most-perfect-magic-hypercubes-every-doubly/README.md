# Most-Perfect Magic Hypercubes of Every Doubly Even Order in Every Dimension m≥ 2, and the Mixed-Box Threshold: A Common Generalization of Ollerenshaw–Brée and Bhargava

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25751520](https://doi.org/10.5281/zenodo.25751520) · [All versions: 10.5281/zenodo.25550442](https://doi.org/10.5281/zenodo.25550442) · [Zenodo record](https://zenodo.org/records/25751520)

**Keywords:** most-perfect magic hypercubes, Krasner-Ranulac factorization, Ollerenshaw-Bree, Bhargava, mixed rectangular hyperboxes, discrete Fourier transform, combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Bhargava (arXiv:2609.26762v2, Corollary 11(b)) enumerates all most-perfect magic hypercubes of order k = 4 in every dimension m ≥ 1 as 4^(m)(2m)!, and in Section 6.3 recalls Ollerenshaw and Brée’s (1998) enumeration in dimension m = 2 for all doubly even orders (OEIS A051235) and highlights a common generalization to arbitrary even order k and dimension m ≥ 2 as a natural and interesting direction. Here we establish that common generalization for all even hypercubes (existence dichotomy) and all doubly even rectangular hyperboxes (exact enumeration), and we determine the exact existence threshold for mixed rectangular hyperboxes containing side lengths congruent to 2 (mod 4). First, a most-perfect magic hypercube of even order k ≥ 2 and dimension m ≥ 2 exists if and only if 4 ∣ k; whenever 4 ∣ k, compactness and completeness automatically force every orthogonal line, great diagonal, and great pandiagonal to be magic. Second, for every hyperbox shape (k₁, …, k_(m)) with 4 ∣ k_(r), a discrete Fourier normal form and a sign-absorbing parity involution produce an exact bijection with pairs consisting of a Krasner–Ranulac mixed-radix factorization of N=_r=1^m k_r and an independent signed permutation of k_(r)/2 elements per axis, giving M_total(k_1,…,k_m)=KR(k_1,…,k_m)_r=1^m (k_r/2)! 2^k_r/2 with an explicit formal multivariable Möbius–Dirichlet generating function. For k = 2^(r) (r ≥ 2), this collapses to ((mr)!)/((r!)^m)((2^r-1)! 2^2^r-1)^m, simultaneously recovering Bhargava’s 4^(m)(2m)! (r = 2), Ollerenshaw–Brée’s counts (m = 2), and 64^(m)(3m)! for k = 8. Third, mixed rectangular most-perfect hyperboxes with some k_(r) ≡ 2 (mod 4) exist only when the count q of such axes is even and at least 2, m ≥ 3, and every such side satisfies k_(r) ≥ 18; the unique smallest shape up to axis order is (4, 18, 30) (N = 2,160), with exactly 4 valid Krasner–Ranulac chains (Section 4). We exhibit an explicit certified (4, 18, 30) witness box, include its complete data file in the reproduction archive, and provide a standalone direct checker verifying Bhargava’s definition without reference to the construction.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| most-perfect-magic-hypercubes-every-doubly-reproduction-1.0.4.zip |  | `32c8a405a3eb0c4e871588daf79d743f1af9c612a84b418d7880a06812fa5eea` | [Zenodo](https://zenodo.org/records/25751520/files/most-perfect-magic-hypercubes-every-doubly-reproduction-1.0.4.zip?download=1) |
| Jung_2026_most-perfect-magic-hypercubes-every-doubly.pdf |  | `ee325216132df167810eaca712aa3d03486ee9bdae1e61eb6ca65bb266942998` | [Zenodo](https://zenodo.org/records/25751520/files/Jung_2026_most-perfect-magic-hypercubes-every-doubly.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `data`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_bhargava_2609_most_perfect.c` (-O0, -O3): `ALL PASS`
- `verify_bhargava_mixed_hyperboxes.c` (-O0, -O3): `VERDICT: ALL_PILLARS_PASS`
- `verify_hyperbox_4_18_30_witness.c` (-O0, -O3): `ALL_CHECKS_PASSED: (4,18,30) WITNESS C99 VERIFIED`
- `Bhargava2609MostPerfectHypercubes.lean`: `'Bhargava2609MostPerfect.thm4_exact_benchmarks' does not depend on any axioms`
- `BhargavaMixedHyperboxes.lean`: `'BhargavaMixedHyperboxes.thm10_infinite_family_interval_inclusion' depends on axioms: [propext, Quot.sound]`
- `Hyperbox4x18x30Witness.lean`: `'Hyperbox4x18x30Witness.thm9_witness_spot_checks' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `independent_check_bk.py` (-ISB, -ISBO): `INDEPENDENT_CHECK_BK_PASS`
- `verify_bhargava_2609_most_perfect.py` (-ISB, -ISBO): `ALL PASS`
- `verify_bhargava_mixed_hyperboxes.py` (-ISB, -ISBO): `VERDICT: ALL_PILLARS_PASS`
- `verify_hyperbox_4_18_30_witness.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: (4,18,30) WITNESS PURE-INTEGER VERIFIED`
- `verify_witness_4_18_30_direct.py` (-ISB, -ISBO): `DIRECT_WITNESS_CHECK_PASS: file=witness_4_18_30.csv perm=1..2160 sum=2333880 faces_2x2=6480 cubes_2x2x2=2160 antipodal=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25751520](https://doi.org/10.5281/zenodo.25751520) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25626587](https://doi.org/10.5281/zenodo.25626587) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617897](https://doi.org/10.5281/zenodo.25617897) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25607674](https://doi.org/10.5281/zenodo.25607674) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25550443](https://doi.org/10.5281/zenodo.25550443) |

## Cite

```bibtex
@misc{jung25550442,
  author = {Jung, Henry Chan},
  title = {Most-Perfect Magic Hypercubes of Every Doubly Even Order in Every Dimension m≥ 2, and the Mixed-Box Threshold: A Common Generalization of Ollerenshaw–Brée and Bhargava},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25751520}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

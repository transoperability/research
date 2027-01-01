# How far does the genus-one balancing inequality for Witten r-spin numbers reach?

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25662676](https://doi.org/10.5281/zenodo.25662676) · [All versions: 10.5281/zenodo.25643634](https://doi.org/10.5281/zenodo.25643634) · [Zenodo record](https://zenodo.org/records/25662676)

**Keywords:** Witten r-spin numbers, balancing inequality, genus one, sharpness, Lorentzian polynomials, B2AGI, Transoperability, Theory of Transoperability, ToT, Witten $r$-spin numbers

## Abstract

Liu, Wei, and Xu (arXiv:2612.38730v1, 23 December 2026) proved the genus-one balancing inequality for Witten r-spin numbers with a primary background when the spin-label gap satisfies a − b ≤ 2 (Theorem 8.3). We show that their argument extends verbatim to a − b ≤ 4 for every r: Lemma 8.4 at k = 0 already yields U ≥ 4B, and the exact algebraic step 4r − t² − 2t ≥ 0 holds for every t = a − b ≤ 4 with a ≤ r − 2 (attaining equality at r = 6, t = 4, p = 1, b = 0), while failing at t = 5 (−7 at r = 7, p = 1, b = 0). Using the four-point formula, we prove exact sharpness of the method: b_(3, r − 1)(0) = r − 3, Lemma 8.4 is sharp at k = 0 and k = 1, and the single-bound transfer U − tB ≥ 0 of (8.11) fails for all t ≥ 3 and r ≥ 5 (specifically, [x³]Z₁(1, r − 1) = −2(t − 2)(r − 3) < 0). This blocks the route of (8.11), not Conjecture 1.2 itself. Finally, for r = 5 we certify t = 1 (m = 6) and t = 2 (m = 16) with zero negatives across all five tests—the authors’ own scheme (8.14)–(8.17) also certifies both cases (with the degree-46 test (8.16) not run in the probe), and a degree-m anchored resolvent induction provides a cheaper certificate inside their method—and classify the t = 3 negatives as (1, 3, 2, 3, 1, 1, 0), all in entry (1, 4). Keywords: Witten r-spin numbers, balancing inequality, genus one, sharpness, Lorentzian polynomials.

Open question. Conjecture 1.2 of [cited in the paper] in genus one for a − b ≥ 5. Start here. Since t = a − b ≤ r − 2, the first unresolved primary-background case is r = 7, a − b = 5; at r = 5 the remaining case is t = 3 with a non-primary background, for which the tables in checks/ provide the Frobenius and Z_(k) terms.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| witten-rspin-genus1-balancing-reproduction-1.0.1.zip |  | `d3808f7cd06696f878dc05dda1614811458f726c275ae6cb8699416a461b3c09` | [Zenodo](https://zenodo.org/records/25662676/files/witten-rspin-genus1-balancing-reproduction-1.0.1.zip?download=1) |
| Jung_2026_witten-rspin-genus1-balancing.pdf |  | `04c8ee9af4e2637d342247767cbc40ab90d38fc755989cf78b5f13a397ce5d2a` | [Zenodo](https://zenodo.org/records/25662676/files/Jung_2026_witten-rspin-genus1-balancing.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `checks`, `paper`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `liu_wei_xu_witten_rspin_genus1.lean`: `'RSpinGenusOne.T10_genus0_c2_exact_equality_margin' depends on axioms: [propext, Quot.sound]`
- `verify_liu_wei_xu_witten_rspin_genus1_c99.c` (-O0, -O3): `FNV1A_64=1a7008acb889ca3c`
- `genus0_remark_check.py` (-ISB, -ISBO): `m=4 r=12: A_k*r^2 = [Fraction(30, 1), Fraction(60, 1), Fraction(60, 1), Fraction(30, 1), Fraction(5, 1)]  claim A_1=A_2=`
- `independent_check.py` (-ISB, -ISBO): `PROBE paper scheme r=5 t=1 m=6: (pos,neg) E1..E4 = ((2078, 0), (9943, 0), (112330, 0), (23408, 0))`
- `probe_paper_scheme.py` (-ISB, -ISBO): `r=5 t=2 m=16 paper-scheme (pos,neg) E1,E2,E4 = ((189400, 0), (274992, 0), (338232, 0))`
- `verify_liu_wei_xu_witten_rspin_genus1.py` (-ISB, -ISBO): `FNV1A_64=1a7008acb889ca3c`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25662676](https://doi.org/10.5281/zenodo.25662676) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25643635](https://doi.org/10.5281/zenodo.25643635) |

## Cite

```bibtex
@misc{jung25643634,
  author = {Jung, Henry Chan},
  title = {How far does the genus-one balancing inequality for Witten r-spin numbers reach?},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25662676}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

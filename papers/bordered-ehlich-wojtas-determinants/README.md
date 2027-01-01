# Eight exact determinants of bordered Ehlich–Wojtas sign matrices and the constants of one sign update

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25660317](https://doi.org/10.5281/zenodo.25660317) · [All versions: 10.5281/zenodo.24887370](https://doi.org/10.5281/zenodo.24887370) · [Zenodo record](https://zenodo.org/records/25660317)

**Keywords:** maximal determinant, sign matrices, Ehlich bound, Schur complement, regression constant, folded normal, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Ehlich’s bound gives a benchmark for eight explicit bordered sign matrices of orders 7, 11, 15, 19, 27, 31, 39, 43. Their cores satisfy the Ehlich–Wojtas Gram identity, and the matrix of order 27 has absolute determinant 11,102,185,620,561,199,104, or 0.807829 of Ehlich’s bound to six decimal places. The bordering row makes the scalar Schur complement one plus the sum of the absolute entries of the inverse applied to the bordering column. Rational arithmetic checks the complements, integer Bareiss elimination checks the determinants, and the Lean 4 kernel checks five auxiliary arithmetic statements. For the circulant cores, Gaussian input gives an exact regression coefficient √(2/π) and a conditional variance bound. In an auxiliary scalar folded-normal model the corresponding output constant is α₁ = 0.8500758205869628…, or 0.5795924878813198… after multiplication by the family constant. The scalar iteration converges to the family ceiling 7^(7/2)/11³. The finite sign-column results below are checked separately. Exact enumeration of all sign columns at m = 6, 10, 14 gives 0.859489, 0.833984 and 0.854125 for the updated absolute moment, and sampling gives 0.849992 and 0.849766 at m = 26 and 42. In addition, all eight Table 1 ratios to Ehlich’s bound are certified by cleared integer inequalities against the exact integer Ehlich squared bounds E_(n)² (eliminating floating-point logarithms), and all eight witnesses are certified as exact fixed points of the alternating sign update T(u) = sgn (R^(T)sgn (Ru)). Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT, maximal determinant, sign matrices, Ehlich bound, Schur complement, regression constant, folded normal.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bordered-ehlich-wojtas-determinants-reproduction-1.0.4.zip |  | `69c5b20166781cc8e186627fedc70377ed763cca8867744e085a5a1bca221825` | [Zenodo](https://zenodo.org/records/25660317/files/bordered-ehlich-wojtas-determinants-reproduction-1.0.4.zip?download=1) |
| Jung_2026_bordered-ehlich-wojtas-determinants.pdf |  | `43cc0e205b4769a294998d7586995ca88c26ce86fdcf3915212dfedb88cec362` | [Zenodo](https://zenodo.org/records/25660317/files/Jung_2026_bordered-ehlich-wojtas-determinants.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `HadamardMaxDet3Mod4_0579.lean`: `'HadamardMaxDet0579.n27_witness_beats_prior' does not depend on any axioms`
- `verify_exact_ehlich_and_fixedpoint_v1.py` (-ISB, -ISBO): `EXACT_EHLICH_FP_PASS checks=29 fails=0 witnesses=8 positive_controls=2 negative_controls=3`
- `verify_hadamard_0579_moments.py` (-ISB, -ISBO): `HADAMARD_0579_MOMENTS_ALL_PASS (8/8 structure, 3/3 anchors, 3/3 enumeration, 7 constants, fixed point, 4/4 counterexampl`
- `verify_hadamard_1step_amp_0579_20261206.py` (-ISB, -ISBO): `HADAMARD_1STEP_AMP_0579_ALL_PASS (8/8 Bareiss witnesses, 3/3 cleared bounds, 3/3 counterexamples)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25660317](https://doi.org/10.5281/zenodo.25660317) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25623300](https://doi.org/10.5281/zenodo.25623300) |

## Cite

```bibtex
@misc{jung24887370,
  author = {Jung, Henry Chan},
  title = {Eight exact determinants of bordered Ehlich–Wojtas sign matrices and the constants of one sign update},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25660317}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

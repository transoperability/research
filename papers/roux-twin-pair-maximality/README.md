# Roux Twin-Pair Decomposition and Exact Column-Maximality for Twenty-Nine- and Thirty-Row Strength-Three Covering Arrays

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25601892](https://doi.org/10.5281/zenodo.25601892) · [All versions: 10.5281/zenodo.25301317](https://doi.org/10.5281/zenodo.25301317) · [Zenodo record](https://zenodo.org/records/25601892)

**Keywords:** covering arrays, Roux doubling, twin-pair decomposition, column maximality, Boolean satisfiability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior work on thirty-row binary strength-three covering arrays fixed a 29 × 64 core C_(29, 64) and used Boolean satisfiability to construct 30-row extensions A₆₅ and A₆₆ with 65 and 66 columns, leaving both the structural origin of C_(29, 64) and 29-row exclusion open. Here we expose the exact Roux twin-pair decomposition C_(29, 64) = R(M₂₁, M₂) into a CA(21; 3, 32, 2) top block and a balanced CA(8; 2, 32, 2) bottom block, and switch the extension assumption from unstructured N = 30 search to twin-pair constrained 0-row (N = 29) and Roux-symmetric 1-row (N = 30) extensions. First, we prove a twin-pair compensation dichotomy for any Roux-doubled core R(M₁, M₂): each symmetric twin bit in row N + 1 forces the appended column’s bottom slice to extend M₂ at strength two, whereas each broken twin bit shifts the burden to M₁. In A₆₅ the 65th column has bottom weight 5 and fails to extend M₂ at five columns, so at least those five twin pairs must be broken (this witness breaks 15); A₆₆ breaks only 1, and that bit can be symmetrized. Second, combining the 6 valid strength-two extensions of M₂ (3 complementary pairs; matching C(8, 4)/2 − 32 = 3 among weight-4 vectors) with exhaustive branch-and-bound over all 2²¹ top slices, we prove that C_(29, 64) admits zero 29-row column extensions and is therefore 0-row column-maximal. Third, symmetrizing the single broken twin bit of A₆₆ yields an exact Roux doubling R(M₂₂, M₂^(′)) of CA(22; 3, 33, 2) and CA(8; 2, 33, 2); exhaustive search over {0, 1}²² shows that M₂₂^(base) admits uniquely one complementary pair of 33rd columns, capping this Roux-symmetric 30-row branch sharply at k = 66.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_roux-twin-pair-maximality.pdf](Jung_2026_roux-twin-pair-maximality.pdf) | 94,155 | `f520e8e70e4e865ea2de4237c09952b580b4c2d79bb7ef28c005cb6bcbc61737` | [Zenodo](https://zenodo.org/records/25601892/files/Jung_2026_roux-twin-pair-maximality.pdf?download=1) |
| roux-twin-pair-maximality-reproduction-1.0.3.zip | 106,225 | `f920dcf3e388bb657bab42e4f94d14e53a84f1a9ea13e6801239c5894c0dd502` | [Zenodo](https://zenodo.org/records/25601892/files/roux-twin-pair-maximality-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ROUX_TWIN_PASS m2_exts=6 pairs=3 n29_ext_sols=0 broken_65=15 broken_66=1 sym_66_ca3=True n22_sym_ext_pairs=1 neg_ctrl=2 `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25601892](https://doi.org/10.5281/zenodo.25601892) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25548022](https://doi.org/10.5281/zenodo.25548022) |
| 1.0.1 | 2026-12-17 | [10.5281/zenodo.25322630](https://doi.org/10.5281/zenodo.25322630) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25301318](https://doi.org/10.5281/zenodo.25301318) |

## Cite

```bibtex
@misc{jung25301317,
  author = {Jung, Henry Chan},
  title = {Roux Twin-Pair Decomposition and Exact Column-Maximality for Twenty-Nine- and Thirty-Row Strength-Three Covering Arrays},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25601892}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

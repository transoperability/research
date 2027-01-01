# Capacity Closure and Tightened Bounds for List-Decodable Algebraic Geometry Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2027-01-02 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25876088](https://doi.org/10.5281/zenodo.25876088) · [All versions: 10.5281/zenodo.25819485](https://doi.org/10.5281/zenodo.25819485) · [Zenodo record](https://zenodo.org/records/25876088)

**Keywords:** algebraic geometry codes, list decoding capacity, generalized Singleton bound, Carmichael function, Garcia-Stichtenoth tower, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Xing, Yuan, and Zhu (Explicit One-Point Algebraic Geometry Codes Achieving List Decoding Capacity, arXiv:2612.40389v1, 2026) construct explicit one-point algebraic geometry codes over constant-size alphabets at error fraction 1 − R − ϵ with list size at most ⌊2(1 − R)/ϵ⌋, leaving a factor-of-2 gap above the generalized Singleton bound L^(*) = ⌈X⌉ (X = (1 − R − ϵ)/ϵ). We tighten four bounds in their framework. First, under the original hypotheses with zero code changes, Theorem 1A gives |S| ≤ ⌊16X/9⌋ + 1 ≤ ⌊2(1 − R)/ϵ⌋ − 1 across 1 − R ≥ ϵ. Second, decoupling the slack budgets via τ ∈ (0, 1), Theorem 1B yields |S| ≤ ⌊(1 + δ)X⌋ + 1 over n-independent alphabets 𝔽_(q^(m)) (hitting exact L^(*) for fixed non-integer X when τ < 1 − X/L^(*), and L^(*) + 1 for integer X). Third, Theorem 2 weakens the standalone combinatorial degree threshold from super-exponential in 1/ϵ to log₂D_(comb) = O_(τ)(1/ϵ) via binomial-moment summation (keeping the Section 4 decoding threshold separate). Fourth, replacing φ(m) by ord_(m)(p) compresses log_(p)(q^(m)) by at least 2^(a − 1) for every squarefree odd modulus m=_j=1^a p_j (a ≥ 1, p_(j) ∤ p), while tightening the Hurwitz genus constant from 16 to 1885/432 < 5 lowers the ρ threshold from 64 to 1885/108 ≈ 17.45 (32 to 1885/216 ≈ 8.73 in Theorem 1B).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_capacity-closure-tightened-bounds-list-decodable.pdf](Jung_2026_capacity-closure-tightened-bounds-list-decodable.pdf) | 138,006 | `43559b5a645d56165eca43bfd7aaa5b369eba2264fa283f3f074a418adc954e1` | [Zenodo](https://zenodo.org/records/25876088/files/Jung_2026_capacity-closure-tightened-bounds-list-decodable.pdf?download=1) |
| capacity-closure-tightened-bounds-list-decodable-reproduction-1.0.8.zip | 165,797 | `64a9aa9f3d6f832f619b5535982e4139edd6ecb848f7aebe9ec12aca4908c2f8` | [Zenodo](https://zenodo.org/records/25876088/files/capacity-closure-tightened-bounds-list-decodable-reproduction-1.0.8.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verify_xing_yuan_zhu_2612_40389_c99.c`, `verify_xing_yuan_zhu_2612_40389_exact.py`, `xing_yuan_zhu_2612_40389_certificates.lean`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_xing_yuan_zhu_2612_40389_c99.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `xing_yuan_zhu_2612_40389_certificates.lean`: `'XingYuanZhu261240389.t16_near_miss_boundary_contrasts' does not depend on any axioms`
- `verify_xing_yuan_zhu_2612_40389_exact.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2027-01-02 | [10.5281/zenodo.25876088](https://doi.org/10.5281/zenodo.25876088) |
| 1.0.7 | 2027-01-02 | [10.5281/zenodo.25871873](https://doi.org/10.5281/zenodo.25871873) |
| 1.0.6 | 2027-01-02 | [10.5281/zenodo.25870252](https://doi.org/10.5281/zenodo.25870252) |
| 1.0.5 | 2027-01-01 | [10.5281/zenodo.25860993](https://doi.org/10.5281/zenodo.25860993) |
| 1.0.4 | 2027-01-01 | [10.5281/zenodo.25859360](https://doi.org/10.5281/zenodo.25859360) |
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25858441](https://doi.org/10.5281/zenodo.25858441) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25850230](https://doi.org/10.5281/zenodo.25850230) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25821644](https://doi.org/10.5281/zenodo.25821644) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25819486](https://doi.org/10.5281/zenodo.25819486) |

## Cite

```bibtex
@misc{jung25819485,
  author = {Jung, Henry Chan},
  title = {Capacity Closure and Tightened Bounds for List-Decodable Algebraic Geometry Codes},
  year = {2027},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25876088}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

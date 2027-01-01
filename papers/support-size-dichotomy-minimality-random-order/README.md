# Support-Size Dichotomy for Minimality of the Random-Order Entropy Permanent Row Factor

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25820509](https://doi.org/10.5281/zenodo.25820509) · [All versions: 10.5281/zenodo.25820508](https://doi.org/10.5281/zenodo.25820508) · [Zenodo record](https://zenodo.org/records/25820509)

**Keywords:** matrix permanent, random-order entropy, row-factor bound, Bregman-Minc inequality, cycle packing, hyperfactorial asymptotics, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve Section 11 Open Problem 5 of The Nguyen (arXiv:2612.40351v1 [math.CO; cs.IT; math.PR], 24 December 2026) across all support sizes k = |supp (a)| ≥ 1 by proving a sharp threshold dichotomy at k ≤ 2 versus k ≥ 3 for pointwise minimality of the random-order entropy permanent row factor ℛ(a). First, for every 2-support nonnegative vector a = (a₁, a₂, 0, …, 0), we prove R(a_1, a_2) = √(a_1^2 + a_2^2), forcing 𝒩(a) ≥ ℛ(a) for every valid symmetric zero-invariant row factor 𝒩 and giving an affirmative answer on the entire infinite family of non-uniform 2-support vectors. Second, we prove a Block-Laplace sufficient condition: for any constant α ≥ 𝒩_(*)(a₀) (the dominated-subvector permanent root supremum, distinguished from the exact-row supremum 𝒩_(*)^(exact)(a₀)), the explicit function 𝒩_(a₀, α) is a valid row factor in every dimension n ≥ 1, so 𝒩_(*)(a₀) < ℛ(a₀) certifies non-minimality at a₀. Third, for every k = m + 1 ≥ 3 and 0 < ε ≤ (1)/(10 m^2) (plus ε = 1/25 at k = 3), we prove by entrywise reduction, strong induction, and cycle packing that per (B) ≤ α_(m)(ε)^(r) for all B ∈ ℳ_(r)^(≤)(1, ε^(m)) while log ℛ(1, ε^(m)) > log α_(m)(ε) strictly. Fourth, we prove the exact leading-order limits lim_(ε → 0⁺)(𝒩_(*)(1, ε^(m)) − 1)/ε² = m/2 versus _ε→ 0^+ (R(1,ε^m)-1)/ε^2 = (m)/(2) P_m^2/(m(m+1)). Beyond a contemporaneous support-3 ray note, no prior derivation of this full k ≤ 2 vs. k ≥ 3 dichotomy and hyperfactorial law was found in a limited search of OpenAlex and Zenodo (arXiv was rate-limited). All finite checks, permutation counts, and symbolic gap witnesses are verified by a standalone pure-integer Python script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| support-size-dichotomy-minimality-random-order-reproduction-1.0.0.zip |  | `7fb990343a037534b8a992a5e42e6fc37f04a3ca5a6494d96a5f4389633c7079` | [Zenodo](https://zenodo.org/records/25820509/files/support-size-dichotomy-minimality-random-order-reproduction-1.0.0.zip?download=1) |
| Jung_2026_support-size-dichotomy-minimality-random-order.pdf |  | `79b8b0fc03e3071706e498089a80ea6f0bc7baff67cc3fed7203cec02c104d4d` | [Zenodo](https://zenodo.org/records/25820509/files/Jung_2026_support-size-dichotomy-minimality-random-order.pdf?download=1) |

## Machine check before release

- `verify_permanent_row_factor.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820509](https://doi.org/10.5281/zenodo.25820509) |

## Cite

```bibtex
@misc{jung25820508,
  author = {Jung, Henry Chan},
  title = {Support-Size Dichotomy for Minimality of the Random-Order Entropy Permanent Row Factor},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820509}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

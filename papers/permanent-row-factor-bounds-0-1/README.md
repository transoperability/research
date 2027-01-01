# Permanent Row-Factor Bounds on (0, 1/2], Orlicz Separation, and Odd-Dimension Lower Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25826808](https://doi.org/10.5281/zenodo.25826808) · [All versions: 10.5281/zenodo.25826807](https://doi.org/10.5281/zenodo.25826807) · [Zenodo record](https://zenodo.org/records/25826808)

**Keywords:** permanent bounds, row factor, random-order entropy, Orlicz norm, Gurvits conjecture, Samorodnitsky conjecture, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve Open Problem 1 and advance Open Problem 3 from The Nguyen (arXiv:2612.40351v1, December 24, 2026, [math.CO; cs.IT; math.PR], primary math.CO) on random-order entropy permanent row factors. Writing φ(x) = Γ(1 + 1/x)^(−x), γ(x) = log (x/φ(x)), ϑ(x) = xγ^(′)(x), w(x)=-(1-x)/(x)log(1-x), F(a) = ∏_(j)(1 − a_(j))^(1 − a_(j)), and ρ(m) = e^(γ(m) + w(m)) ((1/2)=√(2)), we prove first that ℛ(a) ≤ ρ(m)F(a) holds for every probability vector a with m = max_(j)a_(j) ≤ 1/2, with equality iff all nonzero entries equal m (combining Proposition 5.2 on (0, 1/3], digamma cancellation and outward-rounded interval certification on [1/3, 0.446], a tight quadratic envelope on [0.444, 1/2), and Theorem 1.4 at m = 1/2). Second, at m = 12/25 and a = (12/25, 12/25, 1/25), Samorodnitsky’s Orlicz norm satisfies ‖a‖_(Γ) > ρ(0.48)F(a), ruling out passing through ‖⋅‖_(Γ) up to m = 1/2 (without claiming to exclude modified norms; m_(Γ)^(*) ∈ (0.446, 0.48) remains open). Third, for odd dimensions n = 2k + 1 (k ≥ 1), block-triangular matrices A_(2k + 1)(x) prove liminf_k→∞C_2k+1/2^(2k+1)/2≥/√(2)>0.96324 and C₅ ≥ A₅(3/4) = 3 ⋅ 4^(1/4)(16/15)^(15/4) > 5.4043 (numerical comparison with 2C₃ ≈ 5.392 is flagged separately as unproved). A pure-integer Python verifier checks all 36 modules and outward-rounded interval enclosures with zero floats.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_permanent-row-factor-bounds-0-1.pdf |  | `b67b728969873b6450a8c518857a33bf8228df765c956faa00cb66e9905317c5` | [Zenodo](https://zenodo.org/records/25826808/files/Jung_2026_permanent-row-factor-bounds-0-1.pdf?download=1) |
| permanent-row-factor-bounds-0-1-reproduction-1.0.0.zip |  | `11b4b27099b8c7ec41ea4471faade01b5eb32269bbb95e12a6baeb2ecae54e9e` | [Zenodo](https://zenodo.org/records/25826808/files/permanent-row-factor-bounds-0-1-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_permanent_row_factor.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED total=36`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25826808](https://doi.org/10.5281/zenodo.25826808) |

## Cite

```bibtex
@misc{jung25826807,
  author = {Jung, Henry Chan},
  title = {Permanent Row-Factor Bounds on (0, 1/2], Orlicz Separation, and Odd-Dimension Lower Bounds},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25826808}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

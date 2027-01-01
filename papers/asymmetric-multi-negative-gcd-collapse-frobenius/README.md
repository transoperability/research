# Asymmetric Multi-Negative GCD Collapse, Frobenius Absorption, and Global U-ary Packing for Composite Moduli on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25648153](https://doi.org/10.5281/zenodo.25648153) · [All versions: 10.5281/zenodo.25443923](https://doi.org/10.5281/zenodo.25443923) · [Zenodo record](https://zenodo.org/records/25648153)

**Keywords:** two-plane gravitational lensing, Lorentz cut cone, bounded-weight extremal height, Frobenius absorption, asymmetric negative blocks, global U-ary packing, Kneser subgroup stabilizer, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve both open problems of on bounded-weight extremal heights H_(U)^(*)(p, q) on the Lorentz cut-cone boundary of two-plane gravitational lensing, where positive block weights obey 1 ≤ u_(i) ≤ U (U ≥ 2) and negative weights v_(j) ≥ 1 are unrestricted. First, for an arbitrary odd modulus G = _i=1^k p_i^e_i ≥ 3 and any weight cap U ≥ 2—including the non-coprime regime gcd (U, G) > 1—we prove that direct global U-ary geometric packing b_(j + 2) ≡ U^(j)b₂ (mod G) (gcd (b₂, G) = 1, 0 ≤ j ≤ t − 1) achieves complete residue annihilation Σ_(U)(p; G) = ℤ/Gℤ at the minimal count t_(glob) = ⌈log_(U)G⌉ among single-block thin components and bump capacity C_(U)(p) = (U − 1)⌈log_(U)G⌉. This never needs more components than factor-by-factor orthogonal Chinese Remainder Theorem (CRT) U-ary packing ∑_i=1^k ⌈ log_U(p_i^e_i) ⌉ and saves Δ_(t)(G, U) ∈ {0, 1, …, k − 1} of them, attaining the maximal saving k − 1 = 2 at (G, U) = (255, 2), (715, 3), and (255, 4). Second, for arbitrary asymmetric multi-negative block partitions q = (q₁, …, q_(s)) (s ≥ 2, q_(j) ≥ 2, Q = ∑_j=1^s q_j, G = gcd (q₁, …, q_(s))), we establish the Asymmetric Multi-Negative GCD Collapse Theorem: Frobenius balance dissolves every non-shared prime factor dividing some q_(j) but not G. In particular, within the partition class of (a main background, O(1) thin blocks, and one macroscopic outlier), coprime multi-negative partitions (G = 1, including pairwise non-coprime triples such as q = (6, 10, 15)) collapse to lim_(P → ∞)H_(U)^(*)(p, q)/P = 1/Q at t = 0 and U = 1, whereas shared-GCD partitions (G ≥ 3 odd) face a subgroup obstruction through d = gcd (b₂, …, b_(t + 1), G) when d does not divide the outlier size E, and recover the limit 1/Q when ⌈log_(U)G⌉ global U-ary thin components are used; realizations across all outlier fractions γ ∈ (0, 1) are constructed via universal (r + s) × (r + s) block-triangular and outlier-sharing orbit matrices whose determinant factors through _j=1^s (q_j - 1). Representative instances of the constructions, asymptotic bounds, and partial-factor obstructions are checked in pure rational arithmetic via a standalone zero-dependency Python verifier executing 102 primary exact checks (including 31 full-rank Bareiss determinants up to 131 × 131 and 17 composite U-ary sumsets) together with 195 negative-control obstruction checks.

Open question. Multiple macroscopic outliers or unbounded outlier weight: The outlier-sharing construction in the proof of Theorem (in the paper) resolves the entire outlier-fraction range γ ∈ (0, 1) for a single macroscopic outlier E with bounded weight u_(E) < p_(bg). When p instead contains multiple macroscopic outliers E₁, …, E_(m) (m ≥ 2) whose combined mass exceeds (1 − q_(s)/Q)P, or when u_(E) grows with P, does a multi-outlier sharing basis always maintain full rank, or do finite-horizon rank …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_asymmetric-multi-negative-gcd-collapse-frobenius.pdf](Jung_2026_asymmetric-multi-negative-gcd-collapse-frobenius.pdf) | 193,386 | `6ec72eaa57362fc5f8f0cc40955f91c52b1e76636e2db58a7a03575ea71d4a8a` | [Zenodo](https://zenodo.org/records/25648153/files/Jung_2026_asymmetric-multi-negative-gcd-collapse-frobenius.pdf?download=1) |
| asymmetric-multi-negative-gcd-collapse-frobenius-reproduction-1.0.3.zip | 251,734 | `523279bc9420ee38388f7bf852e0b629de169cfeda83987a6cf90de501b70283` | [Zenodo](https://zenodo.org/records/25648153/files/asymmetric-multi-negative-gcd-collapse-frobenius-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_asymm_multigcd.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_asymm_multigcd.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: total_checks=102, full_rank_dets=31, sumsets=17, negative_controls=195, max_dim=131`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25648153](https://doi.org/10.5281/zenodo.25648153) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25544491](https://doi.org/10.5281/zenodo.25544491) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25502013](https://doi.org/10.5281/zenodo.25502013) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25443924](https://doi.org/10.5281/zenodo.25443924) |

## Cite

```bibtex
@misc{jung25443923,
  author = {Jung, Henry Chan},
  title = {Asymmetric Multi-Negative GCD Collapse, Frobenius Absorption, and Global U-ary Packing for Composite Moduli on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648153}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

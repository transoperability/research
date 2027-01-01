# Universal Price of Exact Linear Repair and Corner-Contact Classification

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25816776](https://doi.org/10.5281/zenodo.25816776) · [All versions: 10.5281/zenodo.25790471](https://doi.org/10.5281/zenodo.25790471) · [Zenodo record](https://zenodo.org/records/25816776)

**Keywords:** linear regenerating codes, exact repair, cascade codes, price of exactness, cut-set bound, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Chao Tian (arXiv:2612.41270v1, 24 December 2026) proves that the exact storage–repair-bandwidth tradeoff for linear exact-repair regenerating codes equals the Elyasi–Mohajer cascade tradeoff ℛ_(k, d)^(cas) for all n > d ≥ k ≥ 2, while leaving open whether nonlinear exact-repair codes can strictly beat it. Here we measure the exact geometric gap between this linear exact-repair boundary and the classical Dimakis et al. functional-repair cut-set bound ℛ_(k, d)^(func). First, for all d ≥ k ≥ 2, we classify the corners: the linear corner of mode m lies on the functional boundary exactly when m ∈ {1, k − 1, k} (classical MBR m = 1, MSR m = k, and the interior mode m = k − 1), while every mode 2 ≤ m ≤ k − 2 (k ≥ 4) satisfies an explicit d-independent positive excess lower bound; moreover the two boundaries coincide on the whole segment joining the corners m = k − 1 and m = k (for k = 2 they coincide everywhere). Second, at d = k, in the coordinates ((k + 1)ᾱ, k(k + 1)β̄) the linear exact-repair corners lie on y = x/(x − 1) and the functional boundary tends to y = x²/(2(x − 1)) as k → ∞; we obtain three exact continuum suprema that are strictly above every finite k ≥ 2: radial ratio <3^-2=(9-3√(5))/2≈ 1.145898, storage ratio <3-√(3)≈ 1.267949, and bandwidth ratio < 2 (with chord-m peak 2(m + 1)/(m + 2) < 2). For k = 2 all three ratios equal 1; for k = 3, 4, 5, 6 each is smaller at d = k + 1 than at d = k, and whether all three decrease strictly in u = d − k for every k ≥ 3 remains open.

Open question. Open questions. (1) Analytical monotonicity in u = d − k: For k = 2 the linear and functional boundaries coincide (both have corners (α,β)=((d)/(2d-1),(1)/(2d-1)) and ((1)/(2),(1)/(2(d-1)))), so all three ratios are identically 1. For k = 3, 4, 5, 6 each of the three ratios is smaller at d = k + 1 than at d = k (Table (in the paper)); whether all three decrease strictly as u grows, for every k ≥ 3, remains open. (2) Nonlinear exact-repair window: Because linear exact-repair codes already lie …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-price-exact-linear-repair-three.pdf |  | `0151d26fa319e011f0d7761c77465eba587b8579fa545294c5a00a1f3815f52f` | [Zenodo](https://zenodo.org/records/25816776/files/Jung_2026_universal-price-exact-linear-repair-three.pdf?download=1) |
| universal-price-exact-linear-repair-three-reproduction-1.0.4.zip |  | `17a7644e4e0bdf8bc9f32031955afb0fef9381a1b582259e7cf0354b8bdad1ef` | [Zenodo](https://zenodo.org/records/25816776/files/universal-price-exact-linear-repair-three-reproduction-1.0.4.zip?download=1) |

## Machine check before release

- `TianLinearRepairPoe.lean`: `compiled, no output`
- `verify_tian_linear_repair_poe.c` (-O0, -O3): `LINEAR_REPAIR_POE_PASS_ALL=1`
- `verify_tian_linear_repair_poe.py` (-ISB, -ISBO): `LINEAR_REPAIR_POE_PASS_ALL=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25816776](https://doi.org/10.5281/zenodo.25816776) |
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25802527](https://doi.org/10.5281/zenodo.25802527) |
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25797876](https://doi.org/10.5281/zenodo.25797876) |
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25793480](https://doi.org/10.5281/zenodo.25793480) |
| 1.0.0 | 2026-12-30 | [10.5281/zenodo.25790472](https://doi.org/10.5281/zenodo.25790472) |

## Cite

```bibtex
@misc{jung25790471,
  author = {Jung, Henry Chan},
  title = {Universal Price of Exact Linear Repair and Corner-Contact Classification},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25816776}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

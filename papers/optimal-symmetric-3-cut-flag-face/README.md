# Optimal Symmetric 3-Cut Flag-Face Bound and 5.94x Kalai Margin Expansion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25824700](https://doi.org/10.5281/zenodo.25824700) · [All versions: 10.5281/zenodo.25824699](https://doi.org/10.5281/zenodo.25824699) · [Zenodo record](https://zenodo.org/records/25824700)

**Keywords:** Kalai 3^d conjecture, flag-face inequality, convex polytopes, centrally symmetric polytopes, multi-cut barrier, Kuperberg inequality, B2AGI, Transoperability, Theory of Transoperability, ToT, Kalai $3^d$ conjecture

## Abstract

Bondarenko and Poliakova (arXiv:2612.40105v1) prove F(P)/(d+1) ≤ N(P)^4/(6√(3))^d via an equal-quarter 3-cut, yielding N(P) ≥ (3√(3)π)^d/4 ≈ 2.010055^d for centrally symmetric d-polytopes. Generalizing Propositions A and B to arbitrary cut ranks, we prove that among all symmetric 3-cuts (α, 1/2, 1 − α) the unique global optimum occurs at the root α^(*) ≈ 0.181496 of 40α³ − 32α² + 10α − 1 = 0, raising the base from 6√(3)≈ 10.392305 to D^(*) = 2/((1 − 2α^(*))(1 − 4α^(*))) ≈ 11.458063 (with closed-form radical 9 ⋅ 2^(1/3) at α = 1/6 and rational witness D(2/11) ≈ 11.458005). This boosts the unconditional Kalai lower base to > 2.05971^(d) (5.94× larger excess above 2), while a universal barrier proves no equal (2m − 1)-cut (m ≥ 3) beats 2^(d).

Open question. The packaged pure-Python verifier verify_asymmetric_cut_kalai.py runs with no arguments from the archive root, matches identically under python3 -I and python3 -O (exit 0, stdout SHA-256 c3fbe648826107c900b61426f18b59047d2f5407eab5d8b2e3f35eb47493614c), verifying the 27/16 domination, finite k = 1, 2 counts, cubic bracket, Regime II monotonicity, brute-force marking counts (r = 4, 6, 8, 12), 1-cut barrier, multi-cut barrier (m = 3..20), and cube tightness. Companion ISO C99 and pure Init Lean …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| optimal-symmetric-3-cut-flag-face-reproduction-1.0.0.zip |  | `948779a5706be5e937b849709208581f68cc09557f396edd4d33d0d7d7c5b0a4` | [Zenodo](https://zenodo.org/records/25824700/files/optimal-symmetric-3-cut-flag-face-reproduction-1.0.0.zip?download=1) |
| Jung_2026_optimal-symmetric-3-cut-flag-face.pdf |  | `96417af8c88887f2bd0e15bba59910b770136bcc5bd7d32d54b2acf579c6569e` | [Zenodo](https://zenodo.org/records/25824700/files/Jung_2026_optimal-symmetric-3-cut-flag-face.pdf?download=1) |

## Machine check before release

- `verify_asymmetric_cut_kalai.c` (-O0, -O3): `ASYM_CUT_KALAI_ALL_PASS`
- `verify_asymmetric_cut_kalai.lean`: `'AsymCutKalai.t16_cube_one_cut_tightness_and_propB_index_shift' does not depend on any axioms`
- `verify_asymmetric_cut_kalai.py` (-ISB, -ISBO): `ASYM_CUT_KALAI_ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25824700](https://doi.org/10.5281/zenodo.25824700) |

## Cite

```bibtex
@misc{jung25824699,
  author = {Jung, Henry Chan},
  title = {Optimal Symmetric 3-Cut Flag-Face Bound and 5.94x Kalai Margin Expansion},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25824700}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

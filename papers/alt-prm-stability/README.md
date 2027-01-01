# Half-angle and Jury identities for alternating predictive regret matching+

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-16 · Preprint · 17 pages

[Version DOI: 10.5281/zenodo.25243257](https://doi.org/10.5281/zenodo.25243257) · [All versions: 10.5281/zenodo.24704762](https://doi.org/10.5281/zenodo.24704762) · [Zenodo record](https://zenodo.org/records/25243257)

**Keywords:** predictive regret matching, alternating self-play, Jury criterion, unit-circle roots, zero-sum games, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the alternating predictive regret matching+ update studied by Nguyen, Anagnostides, Zhang, and Sandholm [NAZS, Proposition 6.1 and §9.1], the fixed-support characteristic cubic has a positive half-angle residual for every positive prediction multiplier λ and half-angle param- eter. Writing k = 1 + 2λ and µ∗= 4/k2, the cubic is Schur stable on the real parameter interval 0 < µ < µ∗. At the flip gain µ∗, the sum of the outer coeﬀicients of the reduced Jury row is (2 + 8λ)/k4 > 0, and the cubic factors as (z + 1)(z2 + dz + a0) with d = (1 −4λ −8λ2)/k2 and a0 = 4λ2/k2. For every λ > 0, both roots of the quadratic factor lie strictly inside the open unit disk, transitioning across λ = ( √ 2−1)/4 from two distinct negative real roots to a negative double root and then to a nonreal conjugate pair, while −1 is a simple root with Pz(−1) = 8λ/k > 0 and crossing derivative dz/dµ = −k3/(8λ) < 0 (excluding the degenerate λ = 0 case). The Lean 4 kernel checks the cleared integer identities and

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_alt-prm-stability.pdf](Jung_2026_alt-prm-stability.pdf) | 169,101 | `79f07d21942f559229a6b4a04beb93e7919522fc2e728cbe89c74097f2904109` | [Zenodo](https://zenodo.org/records/25243257/files/Jung_2026_alt-prm-stability.pdf?download=1) |
| alt-prm-stability-reproduction-1.0.4.zip | 202,511 | `e73c0eb4772b764450e4c278c86fedffca97ba5ef0dfe43e9aaab9a48c75fa3f` | [Zenodo](https://zenodo.org/records/25243257/files/alt-prm-stability-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AltPrmStability.lean`: `compiled, no output`
- `Proof.lean`: ` C3.k19_replay_verified._native.native_decide.ax_1_1]`
- `verify_alt_prm_round26_v1.py` (-ISB, -ISBO): `VERIFIED_OK jury=28 a1_scale=7 k19=5`
- `verify_threshold_cubic.py` (-ISB, -ISBO): `THRESHOLD_CUBIC_PASS rationals=1006 real_regime=23 conjugate_regime=983 sqrt2_double_root=1 schur_checks=1006`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-16 | [10.5281/zenodo.25243257](https://doi.org/10.5281/zenodo.25243257) |

## Cite

```bibtex
@misc{jung24704762,
  author = {Jung, Henry Chan},
  title = {Half-angle and Jury identities for alternating predictive regret matching+},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25243257}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

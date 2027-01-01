# Pure-Ray Rigidity, Arbitrary Redundant-Generator Clipping, and Mixed-Addition Immunity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25678510](https://doi.org/10.5281/zenodo.25678510) · [All versions: 10.5281/zenodo.25427968](https://doi.org/10.5281/zenodo.25427968) · [Zenodo record](https://zenodo.org/records/25678510)

**Keywords:** numerical semigroup, Apery set, pure-ray rigidity, redundant generator clipping, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, Frobenius number, coordinate-envelope gap

## Abstract

Previous studies of redundant augmentation of a numerical semigroup presentation S₀ = ⟨x, g₀, …, g_(m − 1)⟩ analyzed single and multiple uniformly scaled blocks q_(k)G₀ and generator-dependent scaling families Q_(j), expressing base lower bounds through coin-problem residual functions ρ_(Q_(j)) and Frobenius upper bounds. Here we establish an elementary unification valid for an arbitrary finite tuple H ⊂ S₀ {0} of redundant generators—including pure multiples, mixed combinations of distinct generators, elements involving the pivot x, and duplicate copies. First, we prove pure-ray rigidity: the base lower bound L_(j) = lb_(S₀)(g_(j)) is precisely the largest integer k ≥ 0 such that kg_(j) ∈ Ap(S₀; x) and ke_(j) is its unique pivot-free representation, with qualifying multiples forming the initial segment {0, …, L_(j)}. Second, defining q_(j)(H) = min {ℓ ∈ ℤ_(≥ 1): ℓg_(j) ∈ H} (with min ∅ = ∞), we prove that the augmented presentation S = ⟨x, G₀, H⟩ preserves Ap(S; x), F(S), and M_(env)^(*)(S; x) identically, clips every base lower bound to lb_(S)(g_(j)) = min (L_(j), q_(j)(H) − 1), forces lb_(S)(h_(t)) = 0 for all h_(t) ∈ H, and inflates the gap by exactly ∑_j=0^m-1 g_j max(0, L_j - q_j(H) + 1). Consequently, all larger multipliers and their Frobenius numbers are irrelevant to this statistic, zero inflation occurs if and only if q_(j)(H) > L_(j) for all j, and every base coordinate satisfies the sharp universal bound q_(j)(H) − 1 whenever q_(j)(H) < ∞. Theorem 1 is illustrated and cross-checked by a pure-integer dual-mode script across eight representative test suites.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_pure-ray-rigidity-arbitrary-redundant-generator.pdf |  | `3de61e8c4834de8e2921ba16ed2fb8cc05de6b22988fb66a15d69911e202d420` | [Zenodo](https://zenodo.org/records/25678510/files/Jung_2026_pure-ray-rigidity-arbitrary-redundant-generator.pdf?download=1) |
| pure-ray-rigidity-arbitrary-redundant-generator-reproduction-1.0.2.zip |  | `370244a4efcce4b387840d17c21df16c88a167a7882f121cb76d3fe50735adb1` | [Zenodo](https://zenodo.org/records/25678510/files/pure-ray-rigidity-arbitrary-redundant-generator-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq48.py` (-ISB, -ISBO): `SUMMARY passed=8 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678510](https://doi.org/10.5281/zenodo.25678510) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25506011](https://doi.org/10.5281/zenodo.25506011) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25427969](https://doi.org/10.5281/zenodo.25427969) |

## Cite

```bibtex
@misc{jung25427968,
  author = {Jung, Henry Chan},
  title = {Pure-Ray Rigidity, Arbitrary Redundant-Generator Clipping, and Mixed-Addition Immunity},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25678510}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

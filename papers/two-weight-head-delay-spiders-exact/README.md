# Two-Weight Head-Delay Spiders: Exact Cross-Head Reach, Fast-Head Acceleration, and Heavy-Head Avoidance Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25623394](https://doi.org/10.5281/zenodo.25623394) · [All versions: 10.5281/zenodo.25623393](https://doi.org/10.5281/zenodo.25623393) · [Zenodo record](https://zenodo.org/records/25623394)

**Keywords:** graph burning, weighted spiders, head-delay asymmetry, path-forest avoidance, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the uniform-delay restriction of our preceding spider burning study (Concept DOI 10.5281/zenodo.25064290) to the minimal non-uniform regime of two-weight head-delay spiders, where the head h carries integer delay W₀ ≥ 1 and every arm vertex carries delay W ≥ 1 (w_(max) = max (W₀, W)). First, we derive the exact cross-head burning reach ρ_(t)(d; W₀, W) for any source at distance d from h in round t, proving that head transit shifts cross-arm reach by ⌊(R − t − dW − W₀)/W⌋ + 1 whenever R − t ≥ dW + W₀. Second, in the fast-head regime (1 ≤ W₀ ≤ W), we prove that ρ₁(0; W₀, W) ≥ ⌊(R − 1)/W⌋, yielding an unconditional off-head resolution b_W_0,W(T) ≤ ⌈√(nW)⌉ whenever ℓ₂ ≤ ρ₁(0; W₀, W), and show strict acceleration below the uniform-W burning number on the 10-vertex (3, 3, 3)-spider at (W₀, W) = (1, 3) with b_(1, 3) = 5 < 6 = b_(3, 3). Third, in the heavy-head regime (W₀ > W), we prove a head-avoidance reduction: placing the final radius-0 source v_(R) = h isolates W₀ completely, giving b_(W₀, W)(T) ≤ 1 + b_(W)(A₁ ⊔ … ⊔ A_(k)) independently of W₀ and preserving the Abdoli Masinan bound ⌈√(n W_0)⌉ even for arbitrarily large W₀.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_two-weight-head-delay-spiders-exact.pdf](Jung_2026_two-weight-head-delay-spiders-exact.pdf) | 84,779 | `2bb610b011a41e25a792be6df37983af7950a430890c83e6746851a9b25f87ee` | [Zenodo](https://zenodo.org/records/25623394/files/Jung_2026_two-weight-head-delay-spiders-exact.pdf?download=1) |
| two-weight-head-delay-spiders-exact-reproduction-1.0.0.zip | 93,337 | `3b9f192a4bc9d0eaab205efe50b2d1bf6a37308720fd32116f02834618e2d711` | [Zenodo](https://zenodo.org/records/25623394/files/two-weight-head-delay-spiders-exact-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `TWO_WEIGHT_SPIDER_PASS ast=(0, 0, 0, 0, 0, 0, 0) reach=2808 cap=144 offhead=107 b_fast=5 b_unif=6 b_heavy10=4 b_heavy13=`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623394](https://doi.org/10.5281/zenodo.25623394) |

## Cite

```bibtex
@misc{jung25623393,
  author = {Jung, Henry Chan},
  title = {Two-Weight Head-Delay Spiders: Exact Cross-Head Reach, Fast-Head Acceleration, and Heavy-Head Avoidance Bounds},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25623394}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

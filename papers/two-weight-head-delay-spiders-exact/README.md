# Two-Weight Head-Delay Spiders: Exact Cross-Head Reach, Fast-Head Acceleration, and Heavy-Head Avoidance Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-29 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25741056](https://doi.org/10.5281/zenodo.25741056) · [All versions: 10.5281/zenodo.25623393](https://doi.org/10.5281/zenodo.25623393) · [Zenodo record](https://zenodo.org/records/25741056)

**Keywords:** graph burning, weighted spiders, head-delay asymmetry, path-forest avoidance, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the uniform-delay restriction of our preceding spider burning study (Concept DOI 10.5281/zenodo.25064290) to the minimal non-uniform regime of two-weight head-delay spiders, where the head h carries integer delay W₀ ≥ 1 and every arm vertex carries delay W ≥ 1 (w_(max) = max (W₀, W)). First, we derive the exact cross-head burning reach ρ_(t)(d; W₀, W) for any source at distance d from h in round t, proving that the cross-arm reach equals ⌊(R − t − dW − W₀)/W⌋ + 1 whenever R − t ≥ dW + W₀ (and 0 otherwise), and satisfies the universal shift identity ρ_(t)(d; W₀, W) = max (0, ρ_(t)(0; W₀, W) − d) for all W₀, W ≥ 1. Second, in the fast-head regime (1 ≤ W₀ ≤ W), we prove that ρ_(t)(0; W₀, W) − ⌊(R − t)/W⌋ ∈ {0, 1} (equaling 1 iff (R − t) mod W ≥ W₀), yielding off-head resolution b_W_0,W(T) ≤ ⌈√(nW)⌉ under the single condition ℓ₂ ≤ ρ₁(0; W₀, W), and show strict acceleration below the uniform-W burning number on the 10-vertex (3, 3, 3)-spider at (W₀, W) = (1, 3) with b_(1, 3) = 5 < 6 = b_(3, 3). Third, in the heavy-head regime (W₀ > W), we prove a head-avoidance reduction: placing the final radius-0 source v_(R) = h isolates W₀ completely, giving b_(W₀, W)(T) ≤ 1 + b_(W)(A₁ ⊔ … ⊔ A_(k)) independently of W₀, and provide a sufficient condition for removing the additive +1, which is also necessary once W₀ ≥ R^(′):= b_(W)(A₁ ⊔ … ⊔ A_(k)) (for the forcing threshold τ, the values R^(′) − 3, R^(′) − 2, R^(′) − 1 and R^(′) all occur); in particular b_W_0,W(T) ≤ ⌈√(n W_0)⌉ for all sufficiently large W₀ at fixed T and W, since the left side is bounded independently of W₀ while the right side grows. (The general Abdoli Masinan conjecture ⌈n w_max⌉ was disproved by Yu for w_(max) ≥ 5; for spiders it was posed as an open problem in and an exact capacity bound implying it has been claimed in. The present paper analyzes the two-weight regime itself: exact reach, acceleration, and avoidance.) For W = 1, we replace an erroneous W = 1 corollary from v1.0.0 with the exact Bonato–Lidbetter path-forest bounds and establish the exact general-W star formula b_(W₀, W)(K_(1, k)) = min (W₀ + 1, k + 1[W ≥ k]) for every k ≥ 1 (in particular b_(W₀, 1)(K_(1, k)) = min (k, W₀ + 1) for k ≥ 2 and b_(W₀, 1)(K_(1, 1)) = 2).

Open question. In the fast-head regime (1 ≤ W₀ < W), what is the exact value or sharp upper bound on b_(W₀, W)(T) when ℓ₂ > ρ₁(0; W₀, W), where Theorem (in the paper) no longer applies?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_two-weight-head-delay-spiders-exact.pdf |  | `ce21557d096f2d764a507012e422418f3f19e702f1929657f94893befc99d1a2` | [Zenodo](https://zenodo.org/records/25741056/files/Jung_2026_two-weight-head-delay-spiders-exact.pdf?download=1) |
| two-weight-head-delay-spiders-exact-reproduction-1.0.8.zip |  | `238a69f99180e55e10c2079c9cdaace8124145fc813748d660d76b9a5896027e` | [Zenodo](https://zenodo.org/records/25741056/files/two-weight-head-delay-spiders-exact-reproduction-1.0.8.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `TWO_WEIGHT_SPIDER_PASS ast=(0, 0, 0, 0, 0, 0, 0) reach=2808 rho_id=12276 fast_shift=651 heavy_shift=465 cap=144 star=216`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-29 | [10.5281/zenodo.25741056](https://doi.org/10.5281/zenodo.25741056) |
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25735840](https://doi.org/10.5281/zenodo.25735840) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25719791](https://doi.org/10.5281/zenodo.25719791) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25706161](https://doi.org/10.5281/zenodo.25706161) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25700655](https://doi.org/10.5281/zenodo.25700655) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25687149](https://doi.org/10.5281/zenodo.25687149) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25676878](https://doi.org/10.5281/zenodo.25676878) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25672768](https://doi.org/10.5281/zenodo.25672768) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623394](https://doi.org/10.5281/zenodo.25623394) |

## Cite

```bibtex
@misc{jung25623393,
  author = {Jung, Henry Chan},
  title = {Two-Weight Head-Delay Spiders: Exact Cross-Head Reach, Fast-Head Acceleration, and Heavy-Head Avoidance Bounds},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25741056}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

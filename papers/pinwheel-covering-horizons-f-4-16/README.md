# Pinwheel Covering Horizons f(4)=16, f(5)=35, and an Exponential Tripling Law

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25822216](https://doi.org/10.5281/zenodo.25822216) · [All versions: 10.5281/zenodo.25822215](https://doi.org/10.5281/zenodo.25822215) · [Zenodo record](https://zenodo.org/records/25822216)

**Keywords:** pinwheel covering, finite horizon, tripling law, density threshold, covering systems, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Aarav Jalan’s Finite Horizons in Pinwheel Covering: How Long Can a Failing Team Keep Going? (arXiv:2612.45509v1, December 24, 2026; cs.DS, math.CO), we settle four open problems completely and make partial exact progress on Problem 1 without invoking the computer-assisted Kawamura–Kobayashi or Mishra optimal density theorem α^(*): (1) we prove Conjecture conj:34567 (λ(3, 4, 5, 6, 7) = 34), f(4) = 16 (g(4) = 15), and f(5) = 35 (g(5) = 34), establishing (3, 4, 5, 6, 7) as the unique unschedulable 5-agent instance with lifetime λ ≥ 32 = 2⁵; (2) defining B₀ = (3, 4, 5, 6, 7) and B_(m + 1) = B_(m) + (34 ⋅ 3^(m) + 1), we prove λ(B_(m)) = 34 ⋅ 3^(m) for every integer m ≥ 0 via a 2-state trap automaton and a 4-word substitution system, yielding f(k) ≥ 34 ⋅ 3^(k − 5) + 1 and f(k)/2^k ≥ (34)/(243)(3/2)^k → ∞ (negatively resolving the boundedness question of Problem 2 and recovering f(6) ≥ 103); (3) we prove elementarily that θ(4) = S₄ = 103/90 and θ(5) = S₅ = 1841/1530 with unique extremal rulers F₄ = (2, 3, 5, 9) and F₅ = (2, 3, 5, 9, 17) (Problem 3 for k = 4, 5, even though f(5) = 35 > 2⁵ breaks cor:theta); and (4) toward Problem 1 (general N remains open), we certify exact rational benchmarks Δ(1..8) and strict stability gaps for N ∈ {3, 5, 6, 7}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_pinwheel-covering-horizons-f-4-16.pdf |  | `279cc766e1dc78bd8999db3751d81fd8a1cb60d03c9de953837e15e77906e745` | [Zenodo](https://zenodo.org/records/25822216/files/Jung_2026_pinwheel-covering-horizons-f-4-16.pdf?download=1) |
| pinwheel-covering-horizons-f-4-16-reproduction-1.0.0.zip |  | `fd5e936781570b40c1706f145b3b4cf477f052e94d0f1bbe74fad3bd123e228d` | [Zenodo](https://zenodo.org/records/25822216/files/pinwheel-covering-horizons-f-4-16-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_jalan_pinwheel_horizon_tripling.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_jalan_pinwheel_horizon_tripling.lean`: `'thm20_concrete_tripling_milestones' depends on axioms: [propext, Quot.sound]`
- `verify_jalan_pinwheel_horizon_tripling.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25822216](https://doi.org/10.5281/zenodo.25822216) |

## Cite

```bibtex
@misc{jung25822215,
  author = {Jung, Henry Chan},
  title = {Pinwheel Covering Horizons f(4)=16, f(5)=35, and an Exponential Tripling Law},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25822216}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

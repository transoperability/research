# Weak Flandrin's Conjecture Fails for d ≥ 4 (d = 2, 3 Open)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25820928](https://doi.org/10.5281/zenodo.25820928) · [All versions: 10.5281/zenodo.25820927](https://doi.org/10.5281/zenodo.25820927) · [Zenodo record](https://zenodo.org/records/25820928)

**Keywords:** Wigner distribution, Flandrin conjecture, Lerner conjecture, Weyl localization operator, convex domains, coherent states, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The weak form of Flandrin’s conjecture (Lerner, 2003, after Flandrin, 1988) asks whether the Weyl localization operator 𝒜_(E) = Op^(w)(1_(E)) satisfies sup_(E ⊂ ℝ^(2d) convex)∥𝒜_(E)∥_(L²(ℝ^(d)) → L²(ℝ^(d))) ≤ C_(d) < ∞. S. Ivan Trapasso (arXiv:2612.40076v1) proved the planar case d = 1 affirmatively and outlined a dented-ball interference heuristic predicting R^(d − 7/2) growth for d ≥ 4, deferring a rigorous proof to a separate forthcoming paper. We convert that heuristic into a complete, elementary, constant-accounted theorem: for every d ≥ 4 and every R ≥ R_(*)(d):= max {16d, 16 ⋅ 16^(d) ⋅ d}, there exists an explicit compact strictly convex domain E_(R) ⊂ ℝ^(2d) with globally C² boundary and positive-definite second fundamental form satisfying ∥𝒜_(E_(R))∥_(L² → L²) ≥ C_(d)R^(d − 7/2) → +∞ as R → ∞. Because d = 4 is the critical threshold of the dented-ball mechanism rather than necessarily the sharp threshold of the conjecture itself, the cases d = 2 and d = 3 remain explicitly open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_weak-flandrin-s-conjecture-fails-d.pdf |  | `927b515f9c0fd9c5f4a75123d3e6de0ab254821d90b5e2e324e8701e537d46b9` | [Zenodo](https://zenodo.org/records/25820928/files/Jung_2026_weak-flandrin-s-conjecture-fails-d.pdf?download=1) |
| weak-flandrin-s-conjecture-fails-d-reproduction-1.0.0.zip |  | `e954927ff85afaa23d76fbb2ea6c71ac752dbd247f4b4f96e6eb2acfc7a08f4c` | [Zenodo](https://zenodo.org/records/25820928/files/weak-flandrin-s-conjecture-fails-d-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_trapasso_2612_40076.c` (-O0, -O3): `STATUS=PASS_ALL`
- `verify_trapasso_2612_40076.lean`: ` Quot.sound]`
- `verify_trapasso_2612_40076.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820928](https://doi.org/10.5281/zenodo.25820928) |

## Cite

```bibtex
@misc{jung25820927,
  author = {Jung, Henry Chan},
  title = {Weak Flandrin's Conjecture Fails for d ≥ 4 (d = 2, 3 Open)},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820928}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

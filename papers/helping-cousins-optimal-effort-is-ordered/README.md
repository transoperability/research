# Helping cousins: optimal effort is ordered by relatedness, but not strictly

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25545056](https://doi.org/10.5281/zenodo.25545056) · [All versions: 10.5281/zenodo.25522544](https://doi.org/10.5281/zenodo.25522544) · [Zenodo record](https://zenodo.org/records/25545056)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, helping cousins, optimal effort is ordered by relatedness, but not strictly

## Abstract

In the kin-selection model of altruism towards cousins introduced by Jeon and Buss (2007), an actor maximizes inclusive fitness W_(ρ)(x) = ρF̃(x) + G(x) over helping effort x ∈ [0, 1], where ρ ∈ [0, 1] is the probability that the putative genetic relation holds, F̃(x) = F(x)/8 is the scaled expected benefit to a cousin (factor 1/8 explicit), and G(x) is the common opportunity-cost function. The ordering of optimal effort by ρ is a direct application of monotone comparative statics (Topkis 1978; Milgrom and Shannon 1994). Here we write out the global, boundary-inclusive proof without differentiability, concavity, or uniqueness assumptions: for any nonempty compact set X ⊂ ℝ, continuous F, G: X → ℝ with F strictly increasing, and 0 ≤ ρ₁ < ρ₂ ≤ 1, every x₁ ∈ arg max_(X)W_(ρ₁) and x₂ ∈ arg max_(X)W_(ρ₂) satisfy x₁ ≤ x₂. We also characterize when ties persist across parameters: the set of ρ supporting any given maximizer x^(*) is a convex interval. Worked examples on [0, 1] with F̃(x) = x/8 illustrate both strict interior ordering (G(x) = −x²/16, giving W_(ρ)(ρ) − W_(ρ)(x) = (ρ − x)²/16 and unique optimum x^(*) = ρ) and total boundary saturation (G(x) = −x/4, giving x^(*) = 0 for every ρ ∈ [0, 1]). A counterexample shows that relaxing strict monotonicity of F to weak monotonicity allows x₁ > x₂. Nothing in this paper tests human behavior. Finite exact rational checks cover 151,875 discrete argmax sets (6,165 ties), parameter-interval convexity checks, and 153 smooth quadratic and boundary comparisons.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_helping-cousins-optimal-effort-is-ordered.pdf |  | `ca67d7d0e43fe6a28da83d2775e9005e799b09db6143da7021398c4f87a43501` | [Zenodo](https://zenodo.org/records/25545056/files/Jung_2026_helping-cousins-optimal-effort-is-ordered.pdf?download=1) |
| helping-cousins-optimal-effort-is-ordered-reproduction-1.0.1.zip |  | `b555babab5a3c88f42445197db8000a8bdb598760e17947d823316d51fcf89b3` | [Zenodo](https://zenodo.org/records/25545056/files/helping-cousins-optimal-effort-is-ordered-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_cousin_effort.log`, `verify_cousin_effort.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_l31.py` (-ISB, -ISBO): `151875 exact argmax sets; 6165 ties; 153 quadratic/boundary comparisons`
- `verify_cousin_effort.py` (-ISB, -ISBO): `two_point_criterion_checks=2916; counterexample_M={0}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25545056](https://doi.org/10.5281/zenodo.25545056) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25522545](https://doi.org/10.5281/zenodo.25522545) |

## Cite

```bibtex
@misc{jung25522544,
  author = {Jung, Henry Chan},
  title = {Helping cousins: optimal effort is ordered by relatedness, but not strictly},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25545056}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

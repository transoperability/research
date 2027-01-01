# Closed-Form Weighted Path-Forest Burning, Isolated-Component Separation, and Arbitrary-Weight Spider Avoidance Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25821580](https://doi.org/10.5281/zenodo.25821580) · [All versions: 10.5281/zenodo.25625738](https://doi.org/10.5281/zenodo.25625738) · [Zenodo record](https://zenodo.org/records/25821580)

**Keywords:** graph burning, weighted path forests, weighted spiders, head-delay independence, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

What explicit closed-form upper bound holds for the burning number of a k-component path forest under uniform vertex delay W ≥ 1, and how does it yield a head-independent bound for spiders with arbitrary vertex weights? Extending our uniform-weight spider framework, we prove such bounds; they are not exact in general (for example, b₁(7P₁) = 7 against the closed-form bound 9, and for the forest (1, 1, 3) at W = 2 the exact value is 3 against the bound 6). First, by a constructive sequential-packing and boundary-waste telescoping argument, we prove that every m-vertex k-component path forest F = P_(ℓ₁) ⊔ … ⊔ P_(ℓ_(k)) with uniform delay W ≥ 1 satisfies b_W(F) ≤ ⌈√(mW)⌉ + k - 1 (and more sharply b_(W)(F) ≤ R_(cap)(m, W) + k − 1 and a waste-reservation bound that tightens 7P₁ to its exact value 7), together with an exact capacity-multiset assignment characterization. For W = 1 this recovers a known bound. Second, we show that the linear +(k − 1) offset cannot in general be reduced to ⌊k/2⌋ even at W = 1: the 7-component forest 7P₁ has b_1(7P_1) = 7 > 6 = ⌈√(7)⌉ + ⌊ 7/2 ⌋. Third, combining this path-forest bound with head-avoidance and pointwise weight monotonicity yields b_w(T) ≤ ⌈(n-1)W_max^arm⌉ + k for every n-vertex k-arm spider T with arbitrary vertex weights w: V(T) → ℤ_(≥ 1), independent of the head delay w(h). When w(h) is small, the value ⌈n w_max⌉ (or the uniform-w_(max) capacity value min {B: cap_(w_(max))(B) ≥ n}) can be smaller than our bound; for W = 1 it is the theorem of Bonato and Lidbetter, and for W ≥ 2 the stronger capacity bound b_(w)(T) ≤ min {B: cap_(w_(max))(B) ≥ n} has been claimed, with a formal verification record, in. We neither use nor re-prove that claim here; our bound is the head-independent estimate that does not rely on it. A reader can apply these bounds directly to weighted path forests and heavy-head spiders without re-solving the uniform-delay packing.

Open question. Open: (1) Can the waste-reservation bound R_(waste)(m, k, W) be tightened further for W ≥ 2 using the component-length distribution? For W = 1 and k ≤ ⌈√(m)⌉ the offset is already improved to about (k − 1)/2 [cited in the paper]. Subtracting the count k₁ of isolated components is already false: (1, 1, 1, 4) at W = 2 has exact value 5 > max (4, R_(cap)(7, 2) + 3 − 3) = 4. (2) While Proposition (in the paper) characterizes b_(W)(F) exactly via capacity-multiset assignment, its computational … Start here: Test the forest (1, 1, 1, 4) with W = 2 (exact b₂ = 5) and (1, 1, 3) with W = 2 (exact b₂ = 3, R_(cap) bound 5, closed-form bound 6) via python3 -I -B verification/verify.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| closed-form-weighted-path-forest-burning-reproduction-1.0.3.zip |  | `704a9ce890767c046eb251bbbc2d9183b5431c1bda9851180fc6ff7af0bee6d7` | [Zenodo](https://zenodo.org/records/25821580/files/closed-form-weighted-path-forest-burning-reproduction-1.0.3.zip?download=1) |
| Jung_2026_closed-form-weighted-path-forest-burning.pdf |  | `8de9e99297f3e929ea952a6be276e99d7ac3c72fe85807a9aae61cbc9f273ba4` | [Zenodo](https://zenodo.org/records/25821580/files/Jung_2026_closed-form-weighted-path-forest-burning.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) forest=441 constructive=441 k1=18 arb=5 neg=3 total=908`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25821580](https://doi.org/10.5281/zenodo.25821580) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25674385](https://doi.org/10.5281/zenodo.25674385) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25666399](https://doi.org/10.5281/zenodo.25666399) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625739](https://doi.org/10.5281/zenodo.25625739) |

## Cite

```bibtex
@misc{jung25625738,
  author = {Jung, Henry Chan},
  title = {Closed-Form Weighted Path-Forest Burning, Isolated-Component Separation, and Arbitrary-Weight Spider Avoidance Bounds},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821580}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

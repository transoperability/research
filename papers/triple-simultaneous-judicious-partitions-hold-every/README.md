# Independent inductive proof of triple simultaneous judicious partitions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25855679](https://doi.org/10.5281/zenodo.25855679) · [All versions: 10.5281/zenodo.25828911](https://doi.org/10.5281/zenodo.25828911) · [Zenodo record](https://zenodo.org/records/25855679)

**Keywords:** graph theory, judicious partitions, max cut, extremal combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In Section 5.2 of arXiv:2612.46745v1 [math.CO] (submitted December 29, 2026), Lin asks whether every finite simple graph G with m edges admits a single k-partition 𝒫 = (V₁, …, V_(k)) simultaneously satisfying the sharp bottleneck bound M(𝒫) ≤ f_(k)(m), the sharp total internal-edge bound S(𝒫) ≤ b_(k)(m), and the weighted bound Φ_(k)(𝒫) = kM(𝒫) + S(𝒫) ≤ 2m/k. Independently and contemporaneously, Wu and Yang (Hexagon 2612.10810v1, December 29, 2026) proved Theorems 1.1–1.2, establishing the full all-i weighted family, the m − 1 strengthening (except K_(kd + 1)), extremal classification, and a deterministic polynomial-time construction. Here we give an alternative proof, independent of Wu and Yang’s argument and building on Lin’s induction, that such a triple simultaneous k-partition exists for every integer k ≥ 2 and every finite simple graph G, closing the arithmetic rounding gap that first appears at k = 7, m = 66 (⌊f₇(66)⌋ = 2, ⌊b₇(66)⌋ = 5, 7 ⋅ 2 + 5 = 19 > 18 = ⌊132/7⌋). Base cases 2 ≤ k ≤ 6 follow analytically from γ_(k) ≤ gcd (2, k)/k together with Lin’s Theorem 1.1 and Lemma 4.2. For k ≥ 7 (q = k − 1 ≥ 6), a Two-Vertex Low-Degree Lemma (a two-vertex variant of Lin’s Lemma 4.4 that retains slack P ≥ q/2) reduces the critical subcase w ≤ τ to the exact parity identity E(k) = −1/k (k even) or −3/(4k) (k odd), while both Subcase 2B (−3/8) and Subcase 2C (−11/8) close under our stronger induction hypothesis IH(q).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_triple-simultaneous-judicious-partitions-hold-every.pdf](Jung_2026_triple-simultaneous-judicious-partitions-hold-every.pdf) | 121,306 | `f3c048f1deea6ac6f372244a9a866f985a9c749584fa827d5185cbc4bb865f63` | [Zenodo](https://zenodo.org/records/25855679/files/Jung_2026_triple-simultaneous-judicious-partitions-hold-every.pdf?download=1) |
| triple-simultaneous-judicious-partitions-hold-every-reproduction-1.0.3.zip | 133,464 | `03014d89658b125852a4dac1af82ce0cd0b936517e9340ed8683567779b90e0b` | [Zenodo](https://zenodo.org/records/25855679/files/triple-simultaneous-judicious-partitions-hold-every-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verify_lin_2612_46745_triple.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_lin_2612_46745_triple.py` (-ISB, -ISBO): `VERDICT=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25855679](https://doi.org/10.5281/zenodo.25855679) |
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25835440](https://doi.org/10.5281/zenodo.25835440) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25831415](https://doi.org/10.5281/zenodo.25831415) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828912](https://doi.org/10.5281/zenodo.25828912) |

## Cite

```bibtex
@misc{jung25828911,
  author = {Jung, Henry Chan},
  title = {Independent inductive proof of triple simultaneous judicious partitions},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25855679}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

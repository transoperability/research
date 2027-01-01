# Neighbor Cancellation and Mutual Veto in Multi-Hub Clusters under avg-EQ

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.12 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25799239](https://doi.org/10.5281/zenodo.25799239) · [All versions: 10.5281/zenodo.25466266](https://doi.org/10.5281/zenodo.25466266) · [Zenodo record](https://zenodo.org/records/25799239)

**Keywords:** avg-EQ, multi-hub cluster, neighbor cancellation, mutual neighbor veto, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

In the complete join P₃ + C₄ under the average-based equal-treatment (avg-EQ) altruistic hedonic game of Kerkmann et al., a single heavy rim hub v₀ (p_(v₀) = 20 pendant leaves, all other vertices carrying one pendant leaf) enjoys universal local-star immunity (σ₀(v₀) = 3 > 0, scaled gap 3p_(v₀) + 98 > 0). Adding a second heavy hub (p = 10) at an adjacent rim vertex v₁ yields a larger scaled gap (401 vs. 158, comparing distinct games with N = 42 and N = 33), whereas placing the same 10-leaf hub at the non-adjacent opposite vertex v₂ flips v₀’s slope to σ_(rim)(v₀) = 3 − 9 = −6 < 0 (scaled gap 14 at p_(v₀) = 20). Even then, common neighbors veto H_(v₀) across the exact window p_(v₀) ∈ [23, 46] (at p_(v₀) = 25, hub gain +16/31 and minimum neighbor gain −38; at p_(v₀) = 46, minimum gain −5/4) until H_(v₀) blocks V for all p_(v₀) ≥ 47 (all-strict, minimum gain +17/12 at 47 and +83/28 at the sample point 50). Theorem 1 proves the exact Neighbor-Cancellation and Non-Neighbor Collapse Law for any core graph C (|V(C)| = m) with non-negative leaf profile {p_(w) ≥ 0}_(w ∈ V(C)): neighbor excess leaves P_(nbr)(w) = ∑_(z ∈ N_(C)(w))(p_(z) − 1) cancel identically from the local-star slope σ(w) = σ₀(w) − P_(out)(w) and yield positive shielding when P_(nbr)(w) > 0, while non-neighbor excess leaves P_(out)(w) = ∑_(z ∉ N_(C)[w])(p_(z) − 1) subtract linearly from σ(w). The persistence of a common neighbor’s veto under simultaneous hub growth is decided by the sign of 2/(a + 1) − 4/(d_(C)(z) + p_(z) + 1), and at the zero boundary by the slope (E + a + 1)/(a + 1) of an exact affine formula (by the intercept (R − 2d_(C)(w₁) − 3)/2 when the slope vanishes; for length-ℓ pendant paths the slope is rescaled by ℓ and the intercept is unchanged, and for arbitrary pendant trees the tree sizes enter only through N and |H_(w)|). Theorem 2 proves by closed-form rational expressions that in P₃ + P₄ with equal weights p_(v₀) = p_(v₂) = p, mutual neighbor veto prevents both H_(v₀) and H_(v₂) from even weakly blocking V for every p ≥ 1 (common rim neighbor 4 has strictly negative gains −2(3p² + 51p + 196)/35 and −(6p² + 46p + 63)/35), whereas in sparse C₈ with p₀ = p₄ = p, the hub star H₀ first weakly blocks V at p = 3 (all-strictly from p = 4). Common neighbors alone do not force a veto (in C₆ with hubs 0, 2, H₀ strictly blocks at p = 4 with minimum gain +1/7). All 210 checks pass in exact rational arithmetic.

Open question. Off the boundary, when two non-adjacent hubs w₁, w₂ both carry p ≥ 0 pendant leaves, each non-hub core member i ∈ N_(C)(w₁) has a quadratic gain g_(i)(p) with leading coefficient [p²]g_(i) = 2/(a_(i) + 1) − 2(1 + 1[i ∼ w₂])/(d_(C)(i) + p_(i) + 1) (where a_(i) = |N_(C)(i) ∩ N_(C)[w₁]|), while each pendant leaf at w₁ has the increasing affine gain N − |H_(w₁)| and the hub w₁ has a rational gain g_(w₁)(p) whose numerator (p + d_(C)(w₁) + 1)g_(w₁)(p) is a monic quadratic in p (so {p ≥ 0: g_(w₁)(p) …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| neighbor-cancellation-non-neighbor-collapse-mutual-reproduction-1.0.12.zip |  | `7f19abe04e19efaa3d8ee4890515b6a16d88c958210d2107efa322a9713604a4` | [Zenodo](https://zenodo.org/records/25799239/files/neighbor-cancellation-non-neighbor-collapse-mutual-reproduction-1.0.12.zip?download=1) |
| Jung_2026_neighbor-cancellation-non-neighbor-collapse-mutual.pdf |  | `32a7fd1b160a311aad92b2fb5d2d012d1cad9c66b911d41e5df36d73efb1c80e` | [Zenodo](https://zenodo.org/records/25799239/files/Jung_2026_neighbor-cancellation-non-neighbor-collapse-mutual.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_multihub_avg_eq.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.12 | 2026-12-31 | [10.5281/zenodo.25799239](https://doi.org/10.5281/zenodo.25799239) |
| 1.0.11 | 2026-12-30 | [10.5281/zenodo.25792035](https://doi.org/10.5281/zenodo.25792035) |
| 1.0.10 | 2026-12-30 | [10.5281/zenodo.25784542](https://doi.org/10.5281/zenodo.25784542) |
| 1.0.9 | 2026-12-30 | [10.5281/zenodo.25777635](https://doi.org/10.5281/zenodo.25777635) |
| 1.0.8 | 2026-12-30 | [10.5281/zenodo.25774535](https://doi.org/10.5281/zenodo.25774535) |
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25770150](https://doi.org/10.5281/zenodo.25770150) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25752795](https://doi.org/10.5281/zenodo.25752795) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25740996](https://doi.org/10.5281/zenodo.25740996) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25733345](https://doi.org/10.5281/zenodo.25733345) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25729081](https://doi.org/10.5281/zenodo.25729081) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25723350](https://doi.org/10.5281/zenodo.25723350) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25507100](https://doi.org/10.5281/zenodo.25507100) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466267](https://doi.org/10.5281/zenodo.25466267) |

## Cite

```bibtex
@misc{jung25466266,
  author = {Jung, Henry Chan},
  title = {Neighbor Cancellation and Mutual Veto in Multi-Hub Clusters under avg-EQ},
  year = {2026},
  version = {1.0.12},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25799239}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

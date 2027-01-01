# Reflection-Aligned Non-Multiplicity Apéry Hybrids: Positive Excess at d = 6, Super-Linear Excess at d = 8, Exact floor((d*d - 6d + 6)/3) Attainment, and Runner-Up Gap Rigidity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25748287](https://doi.org/10.5281/zenodo.25748287) · [All versions: 10.5281/zenodo.25472737](https://doi.org/10.5281/zenodo.25472737) · [Zenodo record](https://zenodo.org/records/25748287)

**Keywords:** numerical semigroups, Apéry sets, non-multiplicity drop, Sidon sets, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S with embedding dimension e(S), Cohen–Macaulay type t(S), multiplicity μ(S), and Apéry drop d_(m)(S) = m − max_(c ∈ ℤ)|{(x, y) ∈ Ap (S, m)²: x + y = c}| relative to a non-multiplicity minimal generator m ∈ msg(S) with m > μ(S), prior constructions established liminf_(d → ∞)T_(max)^(non-mult)(d)/d² ≥ 1/3, positive non-multiplicity excess (t − e > 0) for all d ≥ 7 (already attaining t − e = 3 at d = 7 and t − e = 5 at d = 8), and super-linear non-multiplicity excess (t − e > d − 2) for all d ≥ 9. However, adjoining μ = m − 1 to a shifted-center height-2 Apéry set previously misaligned the reflection center σ/2, incurring unnecessary reflection drop and leaving a −2d linear-term gap below the universal multiplicity height-2 ceiling ⌊(d² − 4d + 1)/3⌋. We introduce reflection-aligned non-multiplicity Apéry hybrids ℛ_(h, k)(K) (h ≥ 2, k ≥ 1, K ≥ 0), centered at σ_(nm) = m + h − 2 so that the adjoined non-multiplicity pair {m − 1, m − 2} reflects directly onto {h − 1, h} ⊆ {1, …, h} with zero additional reflection drop, while the symmetric Sidon core X (of arbitrary parity k = 2q or k = 2q + 1 with self-reflected midpoint μ_(mid) = σ_(nm)/2) gains +k extra height-2 decompositions via (m − 1) + (m + X). This single alignment mechanism simultaneously improves three thresholds from our preceding constructions: 1. Exact linear-term gain and attainment: ℛ_(h, k)(K) has exact drop d_(m) = 3 + h + k, exact runner-up gap Δ = k + 1, and exact excess t(S) − e(S) = hk + ⌊k²/4⌋ − 1, attaining t(S) − e(S) = ⌊(d² − 6d + 6)/3⌋ for every integer d ≥ 7 (closing two-thirds of the linear gap to the multiplicity ceiling) and matching, to the last integer, the upper bound of Proposition for single-adjoined height-(0, 1, 2) sets with reflection-symmetric height-2 part. 2. Lowering the positive-excess threshold to d = 6 (and d ≥ 3): At d = 6, we obtain an explicit hand-checkable witness (m = 16, μ = 15, e = 9, t = 10, t − e = 1 > 0, C^(*) = 80, Δ = 1), as well as a non-aligned witness at m = 20 achieving t − e = 3 (C^(*) = 79, Δ = 2), and together with small low-drop witnesses at d ∈ {3, 4, 5} we establish T_(max)^(non-mult)(d) > 0 if and only if d ≥ 3. 3. Lowering the super-linear threshold from d ≥ 9 to d = 8: At d = 8, we obtain an explicit compact witness (m = 40, μ = 39, e = 25, t = 32, t − e = 7 > 6 = d − 2, C^(*) = 200, Δ = 4), proving super-linear non-multiplicity excess T_(max)^(non-mult)(d) > d − 2 for all d ≥ 8 (and improving d = 9 from 8 to 11). Incrementing K = 0, 1, 2, … provides all-K fixed-drop lifting (m, e, t → ∞ with d_(m), t − e, and Δ strictly invariant). All finite-witness invariants, exact O(m²) drop and gap counts over finite parameter ranges, and four adversarial traps are checked by a standalone zero-dependency exact integer and rational Python verifier, while the all-parameter results rest on the written proofs.

Open question. Super-linear non-multiplicity excess at d ∈ {3, 4, 5}: While Corollary (in the paper)(1) settles positive non-multiplicity excess completely (T_(max)^(non-mult)(d) > 0 ⇔ d ≥ 3), it remains open whether any non-multiplicity pair (S, m) achieves super-linear excess t(S) − e(S) > d − 2 at d ∈ {3, 4, 5}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| reflection-aligned-non-multiplicity-ap-ry-reproduction-1.0.5.zip |  | `5f9e302bb1242d653308db33d405e080b3ac04b9722d2e0b39a147d3cd4281fa` | [Zenodo](https://zenodo.org/records/25748287/files/reflection-aligned-non-multiplicity-ap-ry-reproduction-1.0.5.zip?download=1) |
| Jung_2026_reflection-aligned-non-multiplicity-ap-ry.pdf |  | `6bf39162804c1ef04676b0bb1729628cf70171bacc67468cd9fc7295626f5c29` | [Zenodo](https://zenodo.org/records/25748287/files/Jung_2026_reflection-aligned-non-multiplicity-ap-ry.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `make_fig.py`, `verify_refalignnm.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_refalignnm.py` (-ISB, -ISBO): `VERIFICATION COMPLETE: defects=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25748287](https://doi.org/10.5281/zenodo.25748287) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25648276](https://doi.org/10.5281/zenodo.25648276) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25554311](https://doi.org/10.5281/zenodo.25554311) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25513446](https://doi.org/10.5281/zenodo.25513446) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25479970](https://doi.org/10.5281/zenodo.25479970) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472738](https://doi.org/10.5281/zenodo.25472738) |

## Cite

```bibtex
@misc{jung25472737,
  author = {Jung, Henry Chan},
  title = {Reflection-Aligned Non-Multiplicity Apéry Hybrids: Positive Excess at d = 6, Super-Linear Excess at d = 8, Exact floor((d*d - 6d + 6)/3) Attainment, and Runner-Up Gap Rigidity},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25748287}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

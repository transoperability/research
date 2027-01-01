# Sharp Half-Sum Height Obstructions and Complementary-Involution Bounds on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-30 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25789267](https://doi.org/10.5281/zenodo.25789267) · [All versions: 10.5281/zenodo.25467128](https://doi.org/10.5281/zenodo.25467128) · [Zenodo record](https://zenodo.org/records/25789267)

**Keywords:** Lorentz cut cone, open realizability, block-symmetric matrices, weight height, half-sum bound, quadratic-profile collision, complementary involution, exact rational certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a multi-positive (r, s)-block partition (p; q) ∈ ℤ_(≥ 2)^(r + s) (r, s ≥ 2) with unequal sums P:= ∑_i=1^r p_i ≠ Q:= ∑_j=1^s q_j on the Lorentz cut-cone boundary, the universal linear bound established H^(*)(p; q) ≤ max (P, Q) − 2 and pinned the optimal universal height-to-sum constant c^(*):= sup_(P ≠ Q)H^(*)(p; q)/max (P, Q) inside [(1)/(2), 1], leaving Open Question 1 of: can H^(*)(p; q)/max (P, Q) strictly exceed (1)/(2), and what is the true sharp linear threshold? We answer the first part affirmatively, prove the sharp ceiling for p = (2, 2), and establish a ⌊Q/2⌋ bound under the complementary-involution hypotheses; the universal threshold remains open, with c^* ∈ [(3)/(5), 1]. First, we construct three exact infinite sharpness families with closed-form full-rank witness determinants (): a mod-2 parity-barrier family H^(*)(2, 2; 2, 4m + 3) = 2m + 3 = (Q + 1)/2, a mod-3 quadratic-profile collision family H^(*)(3, 3; 3, 6m + 4) = 3m + 4 = (Q + 1)/2 driven by a rank-collapse mechanism (previously unreported in the searched literature) where a₁(3 − a₁) = b₁(3 − b₁) ∈ {0, 2} identically across all balanced orbits, and an even-sum divisibility family H^(*)(a, k; k, k) = k = Q/2 (k ≥ 3, 2 ≤ a ≤ k − 1, gcd (a, k) = 1). At m = 0, H^*(2, 2; 2, 3)/5 = (3)/(5), strictly raising the universal lower bound to c^* ∈ [(3)/(5), 1] and refuting H^(*) ≤ max (P, Q)/2 infinitely often (Corollary). Second, we prove the complete sharp half-sum bound H^(*)(2, 2; q) ≤ ⌈Q/2⌉ for every s ≥ 2 and q ∈ ℤ_(≥ 2)^(s) with Q ≥ 5 via a three-line second-difference vanishing-functional lemma (and), proving that H^(*)(2, 2; q) ≤ ⌊Q/2⌋ holds universally except on the exact parity-barrier family q = (2, 4m + 3). Third, we introduce a complementary involution on balanced stars that lowers the universal bound of from Q − 2 to ⌊Q/2⌋ (modulo Theorem 2(a) of) for all r, s ≥ 2 whenever, with p, q sorted, P < Q, P₁ = P − p_(r), Q₁ = Q − q_(s), D = Q₁ − P₁: P₁ ≤ min (Q₁, q_(s)), p_(r) ≤ min (q_(s), ⌊Q/2⌋ + 1), and there exists b ∈ {1, …, p_(r) − 1} with D + q_(s)b ≡ 0 (mod p_(r)) (equivalently, g ∣ D for g = gcd (p_(r), q_(s)), with p_(r) ∤ D when g = 1;). A pure-rational standard-library verifier independently audits finite ranges of the closed-form determinants, lower-bound exclusions, and constructed full-rank certificates across 4,062 exact instances (including an exhaustive r = s = 2, Q ≤ 19 strict-ceiling audit), together with a mod-3 collision falsification control.

Open question. Universal Sharp Half-Sum Conjecture. Does H^(*)(p; q) ≤ ⌈max (P, Q)/2⌉ hold universally for every multi-positive partition (p; q) ∈ ℤ_(≥ 2)^(r + s) (r, s ≥ 2) with P ≠ Q? An affirmative answer would simultaneously determine both exact universal constants: c^* = (3)/(5) (uniquely attained at (2, 2; 2, 3)) and limsup_max(P, Q) → ∞ H^*(p; q)/max(P, Q) = (1)/(2).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-half-sum-height-obstructions-quadratic-reproduction-1.0.8.zip |  | `5fbe3f7524389e7ff86c035aa0cf47baf61db6e02bf2fb03b44e38184a8abec2` | [Zenodo](https://zenodo.org/records/25789267/files/sharp-half-sum-height-obstructions-quadratic-reproduction-1.0.8.zip?download=1) |
| Jung_2026_sharp-half-sum-height-obstructions-quadratic.pdf |  | `0fc7332f260799a4b966db5cd16701bea71afe4c1c46e0611a68b25d5aa9dff6` | [Zenodo](https://zenodo.org/records/25789267/files/Jung_2026_sharp-half-sum-height-obstructions-quadratic.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_half_sum_sharp.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_half_sum_sharp.py` (-ISB, -ISBO): `ALL_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-30 | [10.5281/zenodo.25789267](https://doi.org/10.5281/zenodo.25789267) |
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25783312](https://doi.org/10.5281/zenodo.25783312) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25771967](https://doi.org/10.5281/zenodo.25771967) |
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25649248](https://doi.org/10.5281/zenodo.25649248) |
| 1.0.4 | 2026-12-24 | [10.5281/zenodo.25573078](https://doi.org/10.5281/zenodo.25573078) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25561255](https://doi.org/10.5281/zenodo.25561255) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25544791](https://doi.org/10.5281/zenodo.25544791) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25507010](https://doi.org/10.5281/zenodo.25507010) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467129](https://doi.org/10.5281/zenodo.25467129) |

## Cite

```bibtex
@misc{jung25467128,
  author = {Jung, Henry Chan},
  title = {Sharp Half-Sum Height Obstructions and Complementary-Involution Bounds on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25789267}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

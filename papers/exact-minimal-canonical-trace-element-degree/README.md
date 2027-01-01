# Exact Minimal Canonical Trace Element and Degree-Two Threshold for ⟨ x, x-d, x-1, x+1 ⟩

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25799766](https://doi.org/10.5281/zenodo.25799766) · [All versions: 10.5281/zenodo.25624762](https://doi.org/10.5281/zenodo.25624762) · [Zenodo record](https://zenodo.org/records/25799766)

**Keywords:** numerical semigroups, canonical trace, minimal trace element, Frobenius problem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the four-generator numerical semigroup S(p, d) = ⟨x, x − d, x − 1, x + 1⟩ (p ≥ 4, d ≥ 2, x = pd + 2), write p − 3 = q(d + 1) + r with 0 ≤ r ≤ d. Using the standard canonical trace criterion a ∈ tr (S) ⇔ ∃f₀ ∈ PF (S) with a + f₀ − f ∈ S for all f ∈ PF (S) (correcting a sign reversal in v1.0.0), we determine the exact smallest nonzero element m_(tr)(p, d) = min (tr (S(p, d)) {0}) across the family, conditionally on the trace bitmask and the pseudo-Frobenius shift structure D(p, d) = F − PF (S) from our companion classification and verified exhaustively on 176 pairs (2 ≤ d ≤ 12, two full (d + 1)-periods each). Under the corrected sign, the spectrum collapses from four values to three: x − d for d = 2 or odd d, x − 1 for even d ≥ 4 with r ∈ {0, 1, d}, and 2x − d − 1 on the even-d zero-trace locus (d ≥ 4, 2 ≤ r ≤ d − 1). No odd-d semigroup is zero-trace, and no exceptional 2x − d jump occurs. The 𝔪-adic depth k_(min)(p, d) = max {k ≥ 1: tr (S) {0} ⊆ 𝔪^(k)} satisfies k_(min)(p, d) ∈ {1, 2} throughout. Unconditionally for every numerical semigroup, the Frobenius number F = max PF (S) is the unique witness for m_(tr). On the even-d zero-trace locus, the shift formula δ = s(x − 1) + d − 1 (s = ⌊(r − 2)/2⌋) collapses (2x − d − 1) + δ = (s + 2)(x − 1) ∈ S in one line.

Open question. (1) Can the shift formula δ = s(x − 1) + d − 1 in (in the paper) be proved unconditionally from the Apéry set of S(p, d), removing the assumption on [cited in the paper]? (2) For higher offsets x = pd + c (c ≥ 3), the depth can exceed 2. Take (p, d, c) = (4, 16, 7), so x = 71 and S = ⟨55, 70, 71, 72⟩; then tr (S) {0} ⊆ 𝔪³. Indeed, the sums of m elements of {70, 71, 72} fill [70m, 72m], so S = {55k + j: 15m ≤ j ≤ 17m for some 0 ≤ m ≤ k}. The intervals [15m, 17m], 0 ≤ m ≤ 8, meet every residue … Start here. Run python3 -I -B verification/verify_self_w2_p01_oq64.py and inspect the first zero-trace pair (p, d) = (5, 4) (x = 22, D = {0, 1, 3, 4}, m_(tr) = 39) alongside (p, d) = (7, 6) (x = 44, s = 1, δ = 48).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-minimal-canonical-trace-element-degree.pdf |  | `2b7e7e69db8a16146baabe6f94221ac400b9737282c6205b48bd704fec425902` | [Zenodo](https://zenodo.org/records/25799766/files/Jung_2026_exact-minimal-canonical-trace-element-degree.pdf?download=1) |
| exact-minimal-canonical-trace-element-degree-reproduction-1.0.4.zip |  | `501f6f4d6847add8847c8b8738327e044e31a3dc9b2bedaf83880687ccb8fb2c` | [Zenodo](https://zenodo.org/records/25799766/files/exact-minimal-canonical-trace-element-degree-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq64.py` (-ISB, -ISBO): `SUMMARY=8/8 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25799766](https://doi.org/10.5281/zenodo.25799766) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25778187](https://doi.org/10.5281/zenodo.25778187) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673469](https://doi.org/10.5281/zenodo.25673469) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25662865](https://doi.org/10.5281/zenodo.25662865) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624763](https://doi.org/10.5281/zenodo.25624763) |

## Cite

```bibtex
@misc{jung25624762,
  author = {Jung, Henry Chan},
  title = {Exact Minimal Canonical Trace Element and Degree-Two Threshold for ⟨ x, x-d, x-1, x+1 ⟩},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25799766}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

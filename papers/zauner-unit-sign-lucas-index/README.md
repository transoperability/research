# Khodaiemehr's unit-sign condition holds in every dimension, and Lucas polynomials give the unit index

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.25617245](https://doi.org/10.5281/zenodo.25617245) · [All versions: 10.5281/zenodo.25001646](https://doi.org/10.5281/zenodo.25001646) · [Zenodo record](https://zenodo.org/records/25617245)

**Keywords:** SIC-POVM, Zauner's conjecture, real quadratic fields, fundamental units, Lucas polynomials, ray class fields, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Khodaiemehr’s Galois reduction of Zauner’s conjecture (arXiv:2611.01524) is conditional: it deduces SIC existence from the ramification of ∞₋ in the ray class field of F=Q(√((d-3)(d+1))) modulo d^(′)∞₋ (d^(′) = d odd, 2d even) plus further unproved hypotheses (Stark’s conjecture, abelianness, the place law, and Theorem VI.46(ii) on ramification in the squared-overlap field M_(ε), which follows from (C_(d)) only if M_(ε) is the full ray class field modulo d∞₋, as Khodaiemehr notes after Corollary VI.49). He proves the unit-sign condition (C_(d)) when 𝒪_(F)^(×) = ⟨−1, ε_(α)⟩ (ε_α=(d-1+√((d-3)(d+1)))/2) and on a density-0.16132… family; Table 6 checks 4 ≤ d ≤ 20,000. We separate all-d proofs from finite integer checks. Pure algebra (ε_(α)³ = d(d − 2)ε_(α) − (d − 1)) proves (C_(d)) and locates the 2-torsion modulo d^(′) for every d ≥ 4 (); m ∣ r = [𝒪_(F)^(×): ⟨−1, ε_(α)⟩] holds for every d ≥ 4 iff d − 1 = L_(m)(t, σ) with σ = ±1, σ^(m) = 1 and an integer t ≥ 1 (t ≥ 3 if σ = +1) (), giving r = 1 outside 2 X+X^1/3+O(X^1/5) dimensions (Corollary) and odd r, N(η₀) = +1 on Khodaiemehr’s family P (Corollary). Separately, exact integer arithmetic verifies (C_(d)), |G_(d)|, r(d), and P for 4 ≤ d ≤ 500, 12 benchmarks, and 6 cases > 20,000; Lucas enumeration classifies all 300 exceptions (r > 1) in 4 ≤ d ≤ 20,000 (Table 6), 2,088 up to 10⁶, and d = 3^(k) (2 ≤ k ≤ 12). Proving (C_(d)) settles only one ingredient of the reduction; Zauner’s conjecture and Khodaiemehr’s other hypotheses remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_zauner-unit-sign-lucas-index.pdf |  | `34dda86420abb4eb4428ecedaa93928fa3d427dc73606ac94734fe41d508565b` | [Zenodo](https://zenodo.org/records/25617245/files/Jung_2026_zauner-unit-sign-lucas-index.pdf?download=1) |
| zauner-unit-sign-lucas-index-reproduction-1.0.2.zip |  | `cd7d48f8de3e4e696b5370a5be780bbaf7dc562cb562b07bb32e717ff04ece3c` | [Zenodo](https://zenodo.org/records/25617245/files/zauner-unit-sign-lucas-index-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_units.py` (-ISB, -ISBO): `ZAUNER_UNIVERSAL_CD_AND_LUCAS_INDEX_PASS exact_4_500=497/497(even=249,odd_t2m1=10,odd_other=238,in_P=56) table6_20k=1969`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617245](https://doi.org/10.5281/zenodo.25617245) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25232106](https://doi.org/10.5281/zenodo.25232106) |

## Cite

```bibtex
@misc{jung25001646,
  author = {Jung, Henry Chan},
  title = {Khodaiemehr's unit-sign condition holds in every dimension, and Lucas polynomials give the unit index},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25617245}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

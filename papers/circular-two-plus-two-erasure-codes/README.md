# Infinite Families and a Doubling Lift for Binary Circular (2+2)-Erasure Block Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25726757](https://doi.org/10.5281/zenodo.25726757) · [All versions: 10.5281/zenodo.25065920](https://doi.org/10.5281/zenodo.25065920) · [Zenodo record](https://zenodo.org/records/25726757)

**Keywords:** binary linear codes, circular erasures, mixed erasures, parity-check matrix, affine subspaces, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study fixed-length binary linear block codes defined by parity-check matrices H ∈ 𝔽₂^(r × n) (n ≥ 4) that recover every circularly adjacent pair {i, (i + 1) mod n} together with any two additional arbitrary erasures. Unlike delayed streaming codes over packet-erasure channels, circularity here is a structural constraint on the four-erasure patterns of a single finite block. Building on the quotient projection upper bound n ≤ 2^(r − 2) + 1 and the exhaustive r = 5, 6 optima (n = 6 and n = 12) established previously, we prove seven self-contained results for arbitrary redundancy r ≥ 4: (0) a triangle-free edge-sum graph upper bound n ≤ ⌊(2^(r + 1) + 14)/9⌋ for all r ≥ 4 (strictly improving 2^(r − 2) + 1 to n ≤ 2^(r − 2) for every r ≥ 5 and showing r = 4 is the unique redundancy achieving 2^(r − 2) + 1); (1) an explicit bipartite affine construction over 𝔽₂^(k) × 𝔽₂^(k) yielding n(2k) = 2^(k + 1) − 4 for every even r = 2k ≥ 6 (recovering n = 12 at r = 6 without search); (2) an exact structural ceiling n ≤ 2^(k + 1) − 4 within the complementary-affine bipartite class; (3) a universal even-length doubling lift taking any valid circular (2 + 2)-erasure code of redundancy r and even length n ≥ 4 to redundancy r + 2 and length 2n, where the even-length hypothesis is sharp for this suffix assignment; (4) a universal arbitrary-parity colored repeat-cycle suffix lift (r, n) ↦ (r + 2s, mn) for any s ≥ 1 and 2 ≤ m ≤ 2^(s)—yielding arbitrary-parity 2-bit doubling (s = 1, m = 2) and 4-bit 3- and 4-fold lifts (s = 2, m ∈ {3, 4})—together with a repeat-cycle 3-bit suffixing obstruction showing that no m ≥ 3 matching exists in 𝔽₂³, which fixes the exact suffix cost at 2 bits for doubling and 4 bits for 3- and 4-fold lifts; (5) explicit r = 7 constructions of even length n = 18 (verified over 2,160 quartets) and odd length n = 19 (verified over 2,584 quartets, iterating via the arbitrary-parity 2-bit lift to n_(odd)(2k + 1) = 19 ⋅ 2^(k − 3) for k ≥ 3, giving 38, 76,152 at r = 9, 11, 13), plus the exact r = 4 optimum n_(max)(4) = 5 witnessed by (1, 2, 4, 8, 15) and confirmed exhaustively over all 110 normalized n = 6 completions; and (6) an explicit normalized r = 8 witness H_(8, 29) of length n = 29 (verified exhaustively over all 10,179 permitted quartets), proving n_(max)(8) ≥ 29 > 28 and showing that the complementary-affine ceiling 2^(k + 1) − 4 is strictly suboptimal in general starting at r = 8.

Open question. Three problems remain open: (1) determining the exact maximum blocklength n_(max)(r) for r ≥ 7 (currently 19 ≤ n_(max)(7) ≤ 30 and 29 ≤ n_(max)(8) ≤ 58); (2) deciding whether any 4-bit repeat-cycle suffixing lift exists for m ∈ {5, 6, 7, 8} (Theorem (in the paper) reaches m ≤ 4); and (3) determining whether the H_(8, 29) construction exceeding the complementary-affine ceiling 2^(k + 1) − 4 generalizes to an infinite family for r = 2k ≥ 8.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| circular-two-plus-two-erasure-codes-reproduction-1.0.6.zip |  | `f6b93327da84b4925985664f1d47e7d8c501b839d298aeb7daeb220f75970f8d` | [Zenodo](https://zenodo.org/records/25726757/files/circular-two-plus-two-erasure-codes-reproduction-1.0.6.zip?download=1) |
| Jung_2026_circular-two-plus-two-erasure-codes.pdf |  | `316b187bc58c8b7229e25f9e685b8c373c24adc8e437919f40a1df2860c45345` | [Zenodo](https://zenodo.org/records/25726757/files/Jung_2026_circular-two-plus-two-erasure-codes.pdf?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `POSITIVE_CONTROL 12/12 PASS | NEGATIVE_CONTROL 5/5 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25726757](https://doi.org/10.5281/zenodo.25726757) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25675272](https://doi.org/10.5281/zenodo.25675272) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25659417](https://doi.org/10.5281/zenodo.25659417) |
| 1.0.1 | 2026-12-12 | [10.5281/zenodo.25079349](https://doi.org/10.5281/zenodo.25079349) |

## Cite

```bibtex
@misc{jung25065920,
  author = {Jung, Henry Chan},
  title = {Infinite Families and a Doubling Lift for Binary Circular (2+2)-Erasure Block Codes},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25726757}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

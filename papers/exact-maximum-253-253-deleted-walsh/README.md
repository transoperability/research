# An Exact Maximum for a 253 × 253 Deleted Walsh Board in the Gale–Berlekamp Switching Game

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-30 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25786014](https://doi.org/10.5281/zenodo.25786014) · [All versions: 10.5281/zenodo.25327558](https://doi.org/10.5281/zenodo.25327558) · [Zenodo record](https://zenodo.org/records/25786014)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, Gale--Berlekamp switching game, Walsh--Hadamard matrices, bent functions, unbalancing lights, covering radius, exact integer certification

## Abstract

For a sign matrix A ∈ {±1}^(n × n), let M(A) = max_(x, y ∈ {±1}^(n))x^(T)Ay and let G_(n) = min_(A ∈ {±1}^(n × n))M(A) be the Gale–Berlekamp unbalancing constant of order n (equivalently, the minimum achievable number of lit bulbs in the worst initial state is R_(n) = (n² − G_(n))/2). Improving the upper bound for n = 253, we prove that deleting rows {1, 2, 3} and columns {1, 2, 3} from the standard Sylvester Walsh–Hadamard matrix H of order 256 yields a board A with exact switching maximum M(A) = 4005. Consequently, G₂₅₃ ≤ 4005 and R₂₅₃ ≥ 30002, reducing the previous explicit upper bound G₂₅₃ ≤ 4037 by 32 and the normalized ratio G₂₅₃/253^(3/2) from 1.00318 to 0.99523. We further prove that for every m = 2^(r) (r ≥ 4) and every choice of three deleted rows and three deleted columns (not necessarily equal) from H_(m²), one has M ≥ m³ − 6m + 5; thus 4005 is the exact minimum over the entire 3 × 3-deleted H₂₅₆ family. Moreover, flipping any b ≥ 2 distinct surviving entries of a 3 × 3-deleted H₂₅₆ board preserves M ≥ 4005 + 8 − 2b (in particular 4009, 4007, and 4005 for b = 2, 3, 4, respectively; generally M ≥ m³ − 6m + β(R, C) + 8 − 2b for all m = 2^(r) ≥ 16, so reaching M ≤ 4003 requires Hamming distance at least five, six, or seven from every 3 × 3-deleted H₂₅₆ board according as β(R, C) is 5, 7, or 9). Refining the lower bound to the exact corner maximum β(R, C) ∈ {5, 7, 9} of the deleted 3 × 3 block yields M(A) ≥ m³ − 6m + β(R, C), where β is determined by the 𝔽₂-rank of the normalized 2 × 2 Gram pattern (2 ↦ 5, 1 ↦ 7, 0 ↦ 9), with exact tier frequencies 4096/10795, 6048/10795, and 651/10795 for m = 16. Finally, we show that the earlier {74,195,208}-deleted board lies in the β = 7 tier and satisfies M ∈ [4007, 4025] via an explicit 4007 witness and a single affine-hyperplane divisibility argument.

Open question. Is G₂₅₃ ≤ 4003 achievable? By Corollary (in the paper), any board achieving M ≤ 4003 must have Hamming distance at least five, six, or seven from any 3 × 3-deleted H₂₅₆ board with β(R, C) = 5, 7, or 9, respectively; these are necessary distances and do not imply existence at those distances or G₂₅₃ = 4005. A concrete first challenge is to search five-entry flips of A = H ({1, 2, 3} × {1, 2, 3}) for boards strictly below 4005.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-maximum-253-253-deleted-walsh.pdf |  | `8197f7f7d9ab270a8b6b389a1ee96fe84477e9aff58d7cb70aee829f70024796` | [Zenodo](https://zenodo.org/records/25786014/files/Jung_2026_exact-maximum-253-253-deleted-walsh.pdf?download=1) |
| exact-maximum-253-253-deleted-walsh-reproduction-1.0.6.zip |  | `af10f595bbe7eb3174330e498575b19685ae0cb0afd2509b5507e1f7889e8b07` | [Zenodo](https://zenodo.org/records/25786014/files/exact-maximum-253-253-deleted-walsh-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.md`, `SHA256SUMS`, `beta_out_opt.txt`, `beta_out_std.txt`, `out_opt.txt`, `out_std.txt`, `paper.tex`, `verify_beta_refinement.py`, `verify_intake_flag06.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_beta_refinement.py` (-ISB, -ISBO): `BETA_REFINEMENT_VERIFICATION_PASS`
- `verify_intake_flag06.py` (-ISB, -ISBO): `INTAKE_FLAG_06_VERIFICATION_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25786014](https://doi.org/10.5281/zenodo.25786014) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25752718](https://doi.org/10.5281/zenodo.25752718) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25707036](https://doi.org/10.5281/zenodo.25707036) |

## Cite

```bibtex
@misc{jung25327558,
  author = {Jung, Henry Chan},
  title = {An Exact Maximum for a 253 × 253 Deleted Walsh Board in the Gale–Berlekamp Switching Game},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25786014}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# An Exact Maximum for a 253 × 253 Deleted Walsh Board in the Gale–Berlekamp Switching Game

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-18 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25349039](https://doi.org/10.5281/zenodo.25349039) · [All versions: 10.5281/zenodo.25327558](https://doi.org/10.5281/zenodo.25327558) · [Zenodo record](https://zenodo.org/records/25349039)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, Gale--Berlekamp switching game, Walsh--Hadamard matrices, bent functions, unbalancing lights, covering radius, exact integer certification

## Abstract

For a sign matrix A ∈ {±1}^(n × n), let M(A) = max_(x, y ∈ {±1}^(n))x^(T)Ay and let G_(n) = min_(A ∈ {±1}^(n × n))M(A) be the Gale–Berlekamp unbalancing constant of order n (equivalently, the minimum achievable number of lit bulbs in the worst initial state is R_(n) = (n² − G_(n))/2). Answering the upper-bound question for n = 253, we prove that deleting rows {1, 2, 3} and columns {1, 2, 3} from the standard Sylvester Walsh–Hadamard matrix H of order 256 yields a board A with exact switching maximum M(A) = 4005. Consequently, G₂₅₃ ≤ 4005 and R₂₅₃ ≥ 30002, reducing the previous explicit upper bound G₂₅₃ ≤ 4037 by 32 and the normalized ratio G₂₅₃/253^(3/2) from 1.00318 to 0.99523. We further prove that for every m = 2^(r) (r ≥ 4) and every choice of three deleted rows and three deleted columns (not necessarily equal) from H_(m²), one has M ≥ m³ − 6m + 5; thus 4005 is the exact minimum over the entire 3 × 3-deleted H₂₅₆ family. Moreover, flipping any b ≥ 2 distinct surviving entries of a 3 × 3-deleted H₂₅₆ board preserves M ≥ 4005 + 8 − 2b (in particular 4009, 4007, and 4005 for b = 2, 3, 4, respectively; generally m³ − 6m + 5 + 8 − 2b for all m = 2^(r) ≥ 16). Refining the lower bound to the exact corner maximum β(R, C) ∈ {5, 7, 9} of the deleted 3 × 3 block yields M(A) ≥ m³ − 6m + β(R, C), where β is determined by the 𝔽₂-rank of the normalized 2 × 2 Gram pattern (2 ↦ 5, 1 ↦ 7, 0 ↦ 9), with exact tier frequencies 4096/10795, 6048/10795, and 651/10795 for m = 16. Finally, we show that the earlier {74,195,208}-deleted board lies in the β = 7 tier and satisfies M ∈ [4007, 4025] via an explicit 4007 witness and a single affine-hyperplane divisibility argument.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-maximum-253-253-deleted-walsh.pdf](Jung_2026_exact-maximum-253-253-deleted-walsh.pdf) | 156,428 | `c7f4805deb5314e4be696518abfdb9a13abde3a57897a2d36abc7b7ebc47ad2b` | [Zenodo](https://zenodo.org/records/25349039/files/Jung_2026_exact-maximum-253-253-deleted-walsh.pdf?download=1) |
| exact-maximum-253-253-deleted-walsh-reproduction-1.0.2.zip | 179,598 | `b655eace84b013ba525b4710f34b916e6c75bb99622ca5e267dbfc2bf8f3c887` | [Zenodo](https://zenodo.org/records/25349039/files/exact-maximum-253-253-deleted-walsh-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.md`, `SHA256SUMS`, `beta_out_opt.txt`, `beta_out_std.txt`, `out_opt.txt`, `out_std.txt`, `paper.tex`, `verify_beta_refinement.py`, `verify_intake_flag06.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_beta_refinement.py` (-ISB, -ISBO): `BETA_REFINEMENT_VERIFICATION_PASS`
- `verify_intake_flag06.py` (-ISB, -ISBO): `INTAKE_FLAG_06_VERIFICATION_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-18 | [10.5281/zenodo.25349039](https://doi.org/10.5281/zenodo.25349039) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25327559](https://doi.org/10.5281/zenodo.25327559) |

## Cite

```bibtex
@misc{jung25327558,
  author = {Jung, Henry Chan},
  title = {An Exact Maximum for a 253 × 253 Deleted Walsh Board in the Gale–Berlekamp Switching Game},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25349039}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

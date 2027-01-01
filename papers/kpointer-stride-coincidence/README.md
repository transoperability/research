# Simultaneous Coincidence Times, CRT Obstructions, and Single-Run Inverse Recovery for k-Pointer Finite-State Strides Research note · Version 1.0.2

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25612943](https://doi.org/10.5281/zenodo.25612943) · [All versions: 10.5281/zenodo.25288972](https://doi.org/10.5281/zenodo.25288972) · [Zenodo record](https://zenodo.org/records/25612943)

**Keywords:** finite-state dynamics, eventual periodicity, Chinese Remainder Theorem, multi-pointer sampling, cycle detection, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the two-pointer baseline study of finite-state stride comparisons, every pair of observers (a, b) with gcd (λ, b − a) ∣ (s₁ − s₂) matches periodically; one run recovers an unknown λ when b − a = 1, while for larger stride differences two runs with coprime differences suffice. Relaxing the two-pointer restriction to k ≥ 3 simultaneous observers with strides 1 ≤ a₁ < … < a_(k) and offsets s₁, …, s_(k) ≥ 0 reveals three new phenomena. First, we characterize the exact k-way coincidence schedule: at most one transient crossing j_(cross) can occur, while periodic k-way matches form an arithmetic progression of spacing L_(all) = λ/gcd (λ, a₂ − a₁, …, a_(k) − a₁) if and only if every pair (1, r) matches (g_(r) ∣ (s₁ − s_(r))) and their residue classes satisfy the generalized Chinese Remainder Theorem compatibility gcd (L_(r), L_(q)) ∣ (u_(r) − u_(q)). Second, we prove that λ = 3 is the exact minimum cycle length at which every pair (u, v) matches infinitely often yet the 3-way simultaneous match set is empty, witnessed by (a₁, a₂, a₃) = (1, 2, 3) and (s₁, s₂, s₃) = (0, 0, 1) with μ = 0. Third, k ≥ 3 pointers solve inverse λ-recovery in a single unshifted run whenever gcd (a₂ − a₁, …, a_(k) − a₁) = 1, and for μ = 0, λ ≥ 2 the non-coprime arithmetic progression (1, 1 + λ, …, 1 + (k − 1)λ) beats (1, 2, …, k) in total pointer transitions for every k ≥ 2. The coincidence schedule is checked exhaustively on all 1,114 pointed transition systems of order n ≤ 4 (22,280 shifted 3-pointer schedules) and a synthetic μ = 4 transient-crossing witness; the verifier also checks the (1, 3, 4) inverse-recovery formula and the non-coprime cost shortcut on those systems. The cost-optimality statement of(2) and the general-k statements rest on the analytic proofs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| kpointer-stride-coincidence-reproduction-1.0.2.zip | 119,914 | `df49216297093cd7892506374af09ddaa6991d4fa25c09cb186d22e43ca09dbc` | [Zenodo](https://zenodo.org/records/25612943/files/kpointer-stride-coincidence-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_kpointer-stride-coincidence.pdf](Jung_2026_kpointer-stride-coincidence.pdf) | 112,417 | `47e6faa7d37626fbacda5e8442afd8dd77bb07a5688b1d2b6df3a5ceedad6e93` | [Zenodo](https://zenodo.org/records/25612943/files/Jung_2026_kpointer-stride-coincidence.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kpointer_stride.py` (-ISB, -ISBO): `KPOINTER_STRIDE_VERIFIED systems=1114 shifted=22280 empty=4480 cross=1 inverse=1114 cost=1014 crt_min=1 negctrl=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25612943](https://doi.org/10.5281/zenodo.25612943) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547726](https://doi.org/10.5281/zenodo.25547726) |
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25288973](https://doi.org/10.5281/zenodo.25288973) |

## Cite

```bibtex
@misc{jung25288972,
  author = {Jung, Henry Chan},
  title = {Simultaneous Coincidence Times, CRT Obstructions, and Single-Run Inverse Recovery for k-Pointer Finite-State Strides Research note · Version 1.0.2},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25612943}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

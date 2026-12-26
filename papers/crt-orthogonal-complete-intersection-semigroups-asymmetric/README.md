# CRT-Orthogonal Complete-Intersection Semigroups, Asymmetric Box-Cap Frobenius Windows, and Coordinate-Selective Chamber Extinction on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25615265](https://doi.org/10.5281/zenodo.25615265) · [All versions: 10.5281/zenodo.25446146](https://doi.org/10.5281/zenodo.25446146) · [Zenodo record](https://zenodo.org/records/25615265)

**Keywords:** discrete geometry, numerical semigroups, Frobenius windows, B2AGI, Transoperability, Theory of Transoperability, ToT, complete intersections, finite-horizon Frobenius problem, Chinese Remainder Theorem, asymmetric box caps, Lorentz cut cone, exact rational certification

## Abstract

We establish an exact arbitrary-dimension theory of finite-horizon Frobenius windows under asymmetric coordinate box caps V = (V₁, …, V_(s)) ∈ ℤ_(≥ 1)^(s). For any pairwise coprime moduli d₁ > d₂ > … > d_(s) ≥ 2 (s ≥ 2) with D = _j=1^s d_j, let a_(j) = D/d_(j) be the associated CRT-orthogonal complete-intersection generator tuple. We prove that the positive-coordinate Frobenius number is g₊(a) = (s − 1)D, and that every asymmetric box satisfying V_(j) ≥ d_(j) for all j fills the palindromic window I_V(a) = [(s - 1)D + 1, ∑_j=1^s (V_j + 1)a_j - (s - 1)D - 1] with zero holes via an explicit constructive Chinese Remainder Theorem (CRT) algorithm. Conversely, whenever a non-empty subset J ⊆ {1, …, s} drops to V_(j) = d_(j) − 1 while V_(i) ≥ d_(i) (i ∉ J), the missing set I_(V)(a) 𝒮_(V)(a) equals the divisibility union {n ∈ I_(V)(a): ∃ j ∈ J, d_(j) ∣ n} identically, yielding an exact inclusion-exclusion hole count and, under uniform caps V = (d₁ − 1, …, d₁ − 1), the closed-form critical jump H_a(d_1 - 1) = max(0, ∑_j=2^s a_j - (2s - 3)a_1 - 1), and, whenever ∑_j=2^s a_j ≥ (2s - 3)a_1 + 2, the sharp permanent filling threshold V_(perm)(a) = d₁. For general coprime tuples a = (a₁, …, a_(s)) beyond complete intersections, we prove a universal leave-one-out GCD lower bound V_(perm)(a) ≥ max_(j)gcd ({a_(i): i ≠ j}) whenever the corresponding critical window contains a multiple of the divisor. Applied to the Lorentz cut-cone boundary, these theorems lift positive-side weight chambers to arbitrary negative-side dimension s ≥ 2 under asymmetric weight caps with exact Bareiss full-rank (r + s) × (r + s) quadratic cut-variance orbit matrices certified on the tested chambers, and reveal a sharp coordinate-selective chamber extinction and revival mechanism controlled by single-unit cap drops. The theorems are proved in Sections 2–3, and finite witness suites (10 CRT-orthogonal CI tuples, 6 non-CRT-orthogonal triples [each a complete intersection by gluing], and 4 + 6 Lorentz chambers) are independently verified by a standalone zero-float exact rational and integer script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| crt-orthogonal-complete-intersection-semigroups-asymmetric-reproduction-1.0.3.zip | 204,003 | `6801b13142279343fb12f311ba1fb7bb81659374417f9bee75ea6a984704b17f` | [Zenodo](https://zenodo.org/records/25615265/files/crt-orthogonal-complete-intersection-semigroups-asymmetric-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_crt-orthogonal-complete-intersection-semigroups-asymmetric.pdf](Jung_2026_crt-orthogonal-complete-intersection-semigroups-asymmetric.pdf) | 148,538 | `889c85c61c6365be1cd816956259ce3c4b2b0c8732a542bcd2b35ab014158bee` | [Zenodo](https://zenodo.org/records/25615265/files/Jung_2026_crt-orthogonal-complete-intersection-semigroups-asymmetric.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_crtbox_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_crtbox_frob.py` (-ISB, -ISBO): `ALL 5 SUITES PASSED (0 floats, 0 asserts, exact integer/rational verification).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25615265](https://doi.org/10.5281/zenodo.25615265) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25546571](https://doi.org/10.5281/zenodo.25546571) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510603](https://doi.org/10.5281/zenodo.25510603) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25446147](https://doi.org/10.5281/zenodo.25446147) |

## Cite

```bibtex
@misc{jung25446146,
  author = {Jung, Henry Chan},
  title = {CRT-Orthogonal Complete-Intersection Semigroups, Asymmetric Box-Cap Frobenius Windows, and Coordinate-Selective Chamber Extinction on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25615265}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

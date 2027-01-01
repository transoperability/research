# The Exact (1/sqrt(3)) 2^m + 19 Even-Redundancy Theorem

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25396026](https://doi.org/10.5281/zenodo.25396026) · [All versions: 10.5281/zenodo.25396025](https://doi.org/10.5281/zenodo.25396025) · [Zenodo record](https://zenodo.org/records/25396026)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, Covering radius, Binary linear codes, Even redundancy, Second-order cancellation, Depth-offset collapse

## Abstract

For binary linear codes of even redundancy r = 2m and covering radius R = 2, let n₀(2m) denote the smallest length n above which every admissible parity-check configuration is forced to satisfy the half-stratum covering-radius obstruction. Previous uniform all-m upper bounds achieved only a multiplicative factor strictly above the 1/√(3) barrier—most recently n_0(2m) ≤ (5)/(6)· 2^m - 1/2 ≈ 0.58926· 2^m—leaving an exponentially growing gap of order 0.0119 ⋅ 2^(m) columns above (1)/(√(3))· 2^m ≈ 0.57735· 2^m. We eliminate the entire multiplicative gap and prove the exact additive-constant uniform bound n_0(2m) ≤ (2^m)/(√(3)) + 19 for all m ≥ 1.Two structural mechanisms drive the collapse. First, choosing the depth threshold D = ⌊n/4⌋ − 7 = (n − ρ)/4 − 7 (ρ ∈ 0, 1, 2, 3) enforces δ ≤ D < n/4 ≤ t/4 strictly, collapsing the maximum multiplicity parameter from P_(max) = ⌊3t/(t − δ)⌋ ≤ 4 to P_(max) ≤ 3 and trimming two columns (n − 13 ↦ n − 11) inside the half-stratum Cauchy–Schwarz functional. Second, substitutingn = 2^m/{3} + cand D = (n − ρ)/4 + d cancels the leading n⁵ (Case 1) and n⁴ (Case 3) terms identically, while the linear combination (6c + 8d − 2ρ − 43) + 2(6c − 4d + ρ − 129) = 18c − 301 of the second-order numerators eliminates both the depth offset d and the floor remainder ρ simultaneously. This pins the fixed-ρ critical constant at c_(fixed)^(*) = 301/18 ≈ 16.7222, while requiring a single uniform offset d across the worst-case remainders (ρ = 3 for Case 1, ρ = 0 for Case 3) shifts the true uniform-ρ critical point to (c_(unif)^(*), d_(unif)^(*)) = (307/18, −20/3) ≈ (17.0556, −6.6667), explaining why c = 17 fails and locking (c, d) = (18, −7) (additive constant +19, within 17/18 ≈ 0.94 columns of c_(unif)^(*)) as the sharpest uniform integer operating point. Uniform positivity for all m ≥ 6 (n ≥ 55) is certified by 24 strictly positive shifted integer polynomials (16 in Case 1, 3 in Case 2, 5 in Trimmed Case 3), complemented by a direct Case 2 check at m = 5 and a one-line second-moment inequality for m ∈ 1, 2, 3, 4. The resulting bound strictly beats {5}{6}· 2^{m-1/2} for every m ≥ 11, saving 31 columns at r = 24,372 columns at r = 30, and 12,466 columns at r = 40.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-1-sqrt-3-2-m.pdf](Jung_2026_exact-1-sqrt-3-2-m.pdf) | 121,249 | `4ffffe6b37a9f129d9ba5b3e17cb34cd86d521c37797d17b03b70863d3b7521a` | [Zenodo](https://zenodo.org/records/25396026/files/Jung_2026_exact-1-sqrt-3-2-m.pdf?download=1) |
| exact-1-sqrt-3-2-m-reproduction-1.0.0.zip | 136,809 | `5c31e1a1974161ccf74510d103ddf58ef64a64fca44c0287b59cc0021bba75cd` | [Zenodo](https://zenodo.org/records/25396026/files/exact-1-sqrt-3-2-m-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_additive_constant_even_wall.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_additive_constant_even_wall.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: TRUE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25396026](https://doi.org/10.5281/zenodo.25396026) |

## Cite

```bibtex
@misc{jung25396025,
  author = {Jung, Henry Chan},
  title = {The Exact (1/sqrt(3)) 2^m + 19 Even-Redundancy Theorem},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25396026}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

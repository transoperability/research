# A Uniform Analytic Proof of the Odd-Redundancy Wall +1 Theorem: n_0(2m+1) <= 2^m+1 for All m >= 4 via Depth-10 Tangent Envelopes, Exact Subspace-Rigidity Completion, and Strength-3 MacWilliams Universality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-19 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25398136](https://doi.org/10.5281/zenodo.25398136) · [All versions: 10.5281/zenodo.25311135](https://doi.org/10.5281/zenodo.25311135) · [Zenodo record](https://zenodo.org/records/25398136)

**Keywords:** odd redundancy, wall+1 theorem, tangent envelope, subspace rigidity, MacWilliams universality, B2AGI, Transoperability, Theory of Transoperability, ToT, binary linear codes, third-moment sieve, odd-redundancy wall, MacWilliams identities, uniform infinite-family theorem

## Abstract

We prove the first uniform infinite-family exclusion theorem for the binary linear fixed-point problem (A₃(C) ≥ n at minimum distance d ≥ 3): for every odd redundancy r = 2m + 1 with m ≥ 4 (r ∈ {9, 11, 13, 15, 17, 19, …}), no binary linear [n, n − r, d] code with d ≥ 3 and A₃(C) ≥ n exists for any n ≥ 2^(m) + 1, establishing n₀(2m + 1) ≤ 2^(m) + 1 = n_(wall)(2m + 1) + 1 for all integers m ≥ 4. For all m ≥ 7 (r ≥ 15, M = 2^(m) ≥ 128), the proof is completely elementary, closed-form, and computer-free across all three regimes of the depth-10 third-moment sieve, requiring neither the continuous second-moment upper bound t ≤ t_(cont) nor any enumeration of relation codes: 1. Case 1 (Tangent-envelope polynomials): A cubic two-point tangent envelope with B = t − 11, q_(S) = 3, and q_(S^(c)) = ⌊t/2⌋ reduces 4n(S₃^(target) − ∑a_(x)³) > 0 to three shifted bivariate polynomials in (x, w) = (n − 129, t − n − δ_(par)) ∈ ℤ_(≥ 0)² whose 12 univariate coefficient polynomials in x have strictly positive integer coefficients. 2. Case 2 (Exact subspace-rigidity identity): An exact identity for 2(total − S₂^(target)) discharges z_(tot) ≥ M − 1 by completing the square (c − 2s)²/c ≥ 0, and discharges z_(tot) ≤ M/2 − 1 via the shifted quadratic (t)/(6)(5y^2 + 1082y + 57192) > 0 (y = M − 128 ≥ 0). 3. Case 3 (Strength-3 MacWilliams universality): Because every even-weight [δ, k_(R), ≥ 4] relation code ℛ ⊆ 𝔽₂^(δ) has dual strength ≥ 3, the quadratic capacity deficit satisfies the exact code-independent identity 2 gap₂ = −δ(t − δ)(2^(r − 1) − 2t + 2δ). Substituting this into the O(1) Universal Weighted Cauchy–Schwarz Pre-Certificate cancels both δ and L = lcm(1, …, δ) identically, reducing all defects 1 ≤ δ ≤ 10 simultaneously to a single strictly positive polynomial in (x, u) = (n − 129, t − n) ∈ ℤ_(≥ 0)². Combining the uniform theorem for m ≥ 7 with the previously certified finite cases m ∈ {4, 5, 6} (r ∈ {9, 11, 13}) closes the odd-redundancy wall +1 frontier at every odd redundancy r ≥ 9. All algebraic identities and shifted-polynomial certificates are independently verified by a standalone, zero-division pure-integer Python script. Keywords: B2AGI; Transoperability; Theory of Transoperability; ToT; binary linear codes; third-moment sieve; odd-redundancy wall; MacWilliams identities; uniform infinite-family theorem.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| linear-fixed-point-uniform-odd-wall-plus-one-reproduction-1.0.1.zip | 162,954 | `461dfbc1d6d0aa64c6da092e9949dc7260ee0738c3f2e82c799925b773131e98` | [Zenodo](https://zenodo.org/records/25398136/files/linear-fixed-point-uniform-odd-wall-plus-one-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_linear-fixed-point-uniform-odd-wall-plus-one.pdf](Jung_2026_linear-fixed-point-uniform-odd-wall-plus-one.pdf) | 144,095 | `abfade8e27fa039953dcf8f8413f8919b55d274e3aa664a2afc3f5d3f42b97a3` | [Zenodo](https://zenodo.org/records/25398136/files/Jung_2026_linear-fixed-point-uniform-odd-wall-plus-one.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_uniform_odd_wall_plus_one.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: TRUE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-19 | [10.5281/zenodo.25398136](https://doi.org/10.5281/zenodo.25398136) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25311136](https://doi.org/10.5281/zenodo.25311136) |

## Cite

```bibtex
@misc{jung25311135,
  author = {Jung, Henry Chan},
  title = {A Uniform Analytic Proof of the Odd-Redundancy Wall +1 Theorem: n_0(2m+1) <= 2^m+1 for All m >= 4 via Depth-10 Tangent Envelopes, Exact Subspace-Rigidity Completion, and Strength-3 MacWilliams Universality},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25398136}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

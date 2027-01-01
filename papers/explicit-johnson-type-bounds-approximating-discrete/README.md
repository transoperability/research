# Explicit Johnson-type bounds for approximating the discrete logarithm, without Szemerédi's theorem

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25618743](https://doi.org/10.5281/zenodo.25618743) · [All versions: 10.5281/zenodo.25548601](https://doi.org/10.5281/zenodo.25548601) · [Zenodo record](https://zenodo.org/records/25618743)

**Keywords:** discrete logarithm, polynomial approximation, Johnson bound, Sidon sets, B2[c] sets, Lindstrom-Johnson method, rational functions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let p ≥ 3 be a prime, N = p − 1, and g a primitive root modulo p. Recent work of Kopparty, Kothary, and Shankar (arXiv:2610.33452v1) establishes Johnson-type upper bounds (1 + o(1))√(Dp) for univariate polynomials f ∈ 𝔽_(p)[X] of degree D and (1 + o(1))D√(N) for non-zero bivariate polynomials Q ∈ 𝔽_(p)[X, Y] of total degree D agreeing with the discrete logarithm graph {(g^(a), a): 0 ≤ a ≤ N − 1}, using quantitative versions of Szemerédi’s theorem to handle small degrees. We show that the same shift identity (their Proposition 3.3) yields explicit, non-asymptotic bounds with power-saving second-order terms when all integer differences are counted at once via the Erdős–Turán/Lindström B₂[c] inequality, with no wraparound modulo N and no appeal to Szemerédi’s theorem. Specifically: (i) for every odd prime p and every f ∈ 𝔽_(p)[X] of degree 1 ≤ D ≤ p − 1, |T(Y-f(X))| < √(DN) + (DN)^1/4 + 1 and |T(Y − f(X))| ≤ R + Q where R = ⌈√(DN)⌉, Q = ⌈√(R)⌉ (); (ii) for every non-zero Q ∈ 𝔽_(p)[X, Y] of total degree 1 ≤ D < p factoring into irreducibles of degrees d₁, …, d_(ℓ), |T(Q)| ≤ D√(N) + (∑_r=1^ √(d_r)) N^1/4 + (); and (iii) the same B₂[c] counting yields explicit bounds for non-constant rational functions P/R ∈ 𝔽_(p)(X) (P, R coprime, R ≢ 0, c^(*) = max (deg P + deg R, 2deg R) ≥ 1) with no c^(*) < p restriction and for arbitrary contiguous exponent sub-intervals of length L with N replaced by L (). The leading constant stays 1, the linear O(p^(2/5)) bound (Theorem 6.1 of) is not improved, and Conjecture 1.1 of remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_explicit-johnson-type-bounds-approximating-discrete.pdf |  | `a93246314b9e56e665f5dd2fb65e33d890d8290be0fdea335c28fa6eaba84994` | [Zenodo](https://zenodo.org/records/25618743/files/Jung_2026_explicit-johnson-type-bounds-approximating-discrete.pdf?download=1) |
| explicit-johnson-type-bounds-approximating-discrete-reproduction-1.0.2.zip |  | `0c384bf0b559efc67604c29d47746008eca0e85ec98bc589ea5559f1254f61ff` | [Zenodo](https://zenodo.org/records/25618743/files/explicit-johnson-type-bounds-approximating-discrete-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `DlogB2c.lean`: `'Kopparty261033452DlogB2c.benchmarks_beat_coppersmith_shparlinski' does not depend on any axioms`
- `verify_dlog_b2c.c` (-O0, -O3): `ALL_PASS`
- `verify_dlog_b2c.py` (-ISB, -ISBO): `ALL_PASS`
- `verify_rational_cstar.py` (-ISB, -ISBO): `RATIONAL_CSTAR_PASS cases=5 shifts_checked=100`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25618743](https://doi.org/10.5281/zenodo.25618743) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25614739](https://doi.org/10.5281/zenodo.25614739) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25548602](https://doi.org/10.5281/zenodo.25548602) |

## Cite

```bibtex
@misc{jung25548601,
  author = {Jung, Henry Chan},
  title = {Explicit Johnson-type bounds for approximating the discrete logarithm, without Szemerédi's theorem},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618743}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

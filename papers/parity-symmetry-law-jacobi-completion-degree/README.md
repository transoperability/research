# Parity–symmetry law for Jacobi completion and degree-one prolongation of rational-curve bracket tables Research note (v1.0.3)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25554398](https://doi.org/10.5281/zenodo.25554398) · [All versions: 10.5281/zenodo.25290611](https://doi.org/10.5281/zenodo.25290611) · [Zenodo record](https://zenodo.org/records/25554398)

**Keywords:** rational curves, Jacobi identity, Tanaka prolongation, graded Lie algebra, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the baseline study of four candidate bracket tables for rational curves in Hwang’s Conjecture 1.10, setting all unlisted middle-degree brackets to zero caused every table in the single-chain (a, 0) and two-chain (a, a, 0) (a ≥ 2) families to fail the Jacobi identity and forced the degree-one Tanaka prolongation 𝔤₁ to vanish. Relaxing that single assumption—allowing middle-degree brackets [c_(j), c_(a − j)] or [c_(1, j), c_(2, a − j)] on the same graded basis without changing the terminal couplings—reveals an exact parity–symmetry law. A single-chain table (a, 0) admits a Jacobi completion if and only if a ≥ 3 is odd, uniquely via [c_(j), c_(a − j)] = (−1)^(j)w (1 ≤ j < a/2). A two-chain table (a, a, 0) with off-diagonal terminal coupling P_σ = (smallmatrix0&1σ&0smallmatrix) (σ ∈ {−1, +1}) admits a cross-chain Jacobi completion [c_(1, j), c_(2, a − j)] = (−1)^(j)w if and only if σ = (−1)^(a − 1) (alternating for even a, symmetric for odd a), whereas rank-one diagonal coupling P_(diag) = diag (1, 0) is completable if and only if a ≥ 3 is odd. Whenever Jacobi holds, 𝔤₁ becomes nontrivial: a universal one-dimensional prolongation φ_(e) (with α_(e) = −2/a, M_(e) = I_(V), and φ_(e)(w) = 0) survives for every a, giving dim 𝔤₁ = 2 at (3, 0), dim 𝔤₁ = 3 at (2, 2, 0) with P₋₁, and dim 𝔤₁ = 1 for all higher completed members. All claims are proved analytically and verified by a pure-rational Python script over 23 family members and 2 negative controls. Following a post-release review of v1.0.2, this version supplies a complete analytical proof of dim 𝔤₁ = 1 for both two-chain families at all a ≥ 3 and adds the (7, P_(diag)) case to the archived verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| parity-symmetry-law-jacobi-completion-degree-reproduction-1.0.3.zip |  | `4bcb8fbee6866bb98bb207014ef7578be38e88d148ca1eed8f0ac938d2fd9668` | [Zenodo](https://zenodo.org/records/25554398/files/parity-symmetry-law-jacobi-completion-degree-reproduction-1.0.3.zip?download=1) |
| Jung_2026_parity-symmetry-law-jacobi-completion-degree.pdf |  | `e1cacb96994be377c6345294d158d87a01ca006f02eabad270452a9e6fe4db9d` | [Zenodo](https://zenodo.org/records/25554398/files/Jung_2026_parity-symmetry-law-jacobi-completion-degree.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_jacobi_completion.py` (-ISB, -ISBO): `JACOBI_COMPLETION_VERIFIED single=8 two_offdiag=10 two_diag=5 phi_e=12 neg_ctrl=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25554398](https://doi.org/10.5281/zenodo.25554398) |
| 1.0.2 | 2026-12-21 | [10.5281/zenodo.25487115](https://doi.org/10.5281/zenodo.25487115) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25459410](https://doi.org/10.5281/zenodo.25459410) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25290612](https://doi.org/10.5281/zenodo.25290612) |

## Cite

```bibtex
@misc{jung25290611,
  author = {Jung, Henry Chan},
  title = {Parity–symmetry law for Jacobi completion and degree-one prolongation of rational-curve bracket tables Research note (v1.0.3)},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25554398}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

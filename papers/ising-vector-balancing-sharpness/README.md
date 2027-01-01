# Exact Spectral Gap Sharpness for the Vector-Balancing Ising Model: gap(P) = α0/n and rhoMLSI(P) ≤ 2α0/n

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25613775](https://doi.org/10.5281/zenodo.25613775) · [All versions: 10.5281/zenodo.25613774](https://doi.org/10.5281/zenodo.25613774) · [Zenodo record](https://zenodo.org/records/25613775)

**Keywords:** Ising model, Glauber dynamics, spectral gap, modified log-Sobolev inequality, approximate tensorization, vector balancing, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the vector-balancing Ising distribution introduced by Guo, Spielman, and Zhang (arXiv:2610.18639v2) with vectors v₁, …, v_(n) satisfying ∥v_(i)∥² ≤ 1 − α₀ (α₀ ∈ (0, 1)), we prove that the Glauber dynamics spectral gap bound gap(P) ≥ α₀/n (their Theorem 2) and the approximate tensorization of variance constant 1/α₀ (their Lemma 10) are exact. Specifically, on any configuration of ⌊n/2⌋ mutually orthogonal pairs of parallel vectors of squared norm 1 − α₀ (with an additional zero vector when n is odd) and zero external field, the antisymmetric coordinate difference f(σ) = σ₁ − σ₂ attains exact equality in Lemma 10 and satisfies Pf = (1 − α₀/n)f, yielding gap(P) = α₀/n exactly for every n ≥ 2 and every α₀ ∈ (0, 1). By the standard comparison ρ_(MLSI)(P) ≤ 2 gap(P), these configurations satisfy ρ_(MLSI)(P) ≤ 2α₀/n, so the conjectured modified log-Sobolev order cannot be improved beyond a factor of 2. We also record two short remarks: the collapse of the standard log-Sobolev constant to at most 1/(⌊n²/4⌋log ((2 − α₀)/α₀)) on all-parallel vectors, and the Holley–Stroock lower bound on orthogonal pairs (contrasted with the general (α₀/(2 − α₀))^(k)/n decay). All algebraic claims are accompanied by exact integer/rational verification scripts and a Lean 4 ring-identity file; no modified log-Sobolev constant is machine-checked.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_ising-vector-balancing-sharpness.pdf |  | `bccead2b1f84d19ee80053656114859345e3f815b5c6e639a3106031108506e7` | [Zenodo](https://zenodo.org/records/25613775/files/Jung_2026_ising-vector-balancing-sharpness.pdf?download=1) |
| ising-vector-balancing-sharpness-reproduction-1.0.0.zip |  | `9e8c536f71f8f0e9ff73c3a2aa711b1e215d5d52210b43f7afae6f7e69221062` | [Zenodo](https://zenodo.org/records/25613775/files/ising-vector-balancing-sharpness-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SpielmanGuoZhangIsingMlsi.lean`: `'SpielmanGuoZhangIsingMlsi.thm16_two_point_variance_exact' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_sgz_ising_mlsi_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_sgzpair.py` (-ISB, -ISBO): `CHECKS=70 FAILED=0`
- `verify_sgz_ising_mlsi.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25613775](https://doi.org/10.5281/zenodo.25613775) |

## Cite

```bibtex
@misc{jung25613774,
  author = {Jung, Henry Chan},
  title = {Exact Spectral Gap Sharpness for the Vector-Balancing Ising Model: gap(P) = α0/n and rhoMLSI(P) ≤ 2α0/n},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25613775}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

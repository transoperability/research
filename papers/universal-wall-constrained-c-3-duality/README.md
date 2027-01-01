# Universal Wall-Constrained C^3 Duality and Simultaneous Three-Point Extremal Attainment Under Prescribed Mean, Mean Absolute Deviation, and Variance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25626498](https://doi.org/10.5281/zenodo.25626498) · [All versions: 10.5281/zenodo.25522909](https://doi.org/10.5281/zenodo.25522909) · [Zenodo record](https://zenodo.org/records/25626498)

**Keywords:** bounded distributions, Hermite duality, mean absolute deviation, variance constraints, third derivative, extremal attainment, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a centered random variable Y supported on [−L, R] (L, R > 0, L + R = 1, T = max (L, R) > S = min (L, R)) with prescribed mean absolute deviation 𝔼|Y| = d ∈ (0, 2ST) and variance 𝔼Y² = v in the wall-constrained asymmetric regime v_(min)(L, d) ≤ v ≤ d − ST, previous work established simultaneous three-point attainment for even central moments 𝔼[Y^(2k)] (k ≥ 1) via a Bernoulli-inequality bound on the short side [0, S]. We prove that this restriction is unnecessary: introducing the auxiliary function g(t) = ϕ(t) − tϕ^(′)(t) + a₂t² yields a one-line integral identity Sh^(′)(S) = g(S) − g(w) = −∫_(S)^(w)t(2a₂ − ϕ^(″)(t)) dt ≤ 0 that closes the matched (P_(w, T), Q) dual certificate for every functional ϕ ∈ C¹([0, T]) with ϕ^(″) continuous on (0, T] and ϕ^(‴) ≥ 0 on (0, T) (and reverses to a sharp lower bound when ϕ^(‴) ≤ 0). Thus the three-point law ω_(S, d, v) on {−T, −w, S} (or its sign reflection when R > L) attains the exact wall-constrained optimum W_(ϕ)(L, d, v) = p_(T)ϕ(T) + p_(w)ϕ(w) + p_(S)ϕ(S) simultaneously for fractional powers t^(p) (p > 2), exponentials e^(λt) (λ > 0), even MGFs cosh (λt), and the rational resolvent (1 − θt)⁻¹ (0 < θ < 1/T), with the reverse lower bound for (1 + θt)⁻¹ (θ > 0), with exact C⁰ seam agreement with the unconstrained Hermite bound H_(ϕ) at v = d − ST. All identities, residuals, and witness values are certified by a pure exact-rational Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-wall-constrained-c-3-duality.pdf |  | `25ccd301fac9bb0d26f3b1f104eab85aa220fa8e8a0fd17c4ceb5f3bd627502f` | [Zenodo](https://zenodo.org/records/25626498/files/Jung_2026_universal-wall-constrained-c-3-duality.pdf?download=1) |
| universal-wall-constrained-c-3-duality-reproduction-1.0.1.zip |  | `daf33ea068cd51140277cd37a6febc70de4dd1c87da634a91791030bb510ffce` | [Zenodo](https://zenodo.org/records/25626498/files/universal-wall-constrained-c-3-duality-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_wall_general_c3.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_wall_general_c3.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626498](https://doi.org/10.5281/zenodo.25626498) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25522911](https://doi.org/10.5281/zenodo.25522911) |

## Cite

```bibtex
@misc{jung25522909,
  author = {Jung, Henry Chan},
  title = {Universal Wall-Constrained C^3 Duality and Simultaneous Three-Point Extremal Attainment Under Prescribed Mean, Mean Absolute Deviation, and Variance},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626498}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

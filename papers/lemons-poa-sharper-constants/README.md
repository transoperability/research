# Sharper price-of-anarchy constants in markets for lemons

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25617797](https://doi.org/10.5281/zenodo.25617797) · [All versions: 10.5281/zenodo.25546810](https://doi.org/10.5281/zenodo.25546810) · [Zenodo record](https://zenodo.org/records/25617797)

**Keywords:** price of anarchy, markets for lemons, interdependent valuations, convex order, Gini mean difference, log-concave distributions, bilateral trade, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Durvasula and Roughgarden (arXiv:2611.14858v1) establish constant-factor (in signal rarity) price-of-anarchy lower bounds for sequential equilibria in bilateral trade with interdependent valuations and asymmetric information, reducing equilibrium welfare to an auxiliary independent-private-values market. Under their exact admissibility definitions, we tighten each modular inequality in that reduction without adding hypotheses. First, for a nonnegative variable C dominated in convex order by an exponential variable of mean μ, we prove the exact lower-tail bound 𝔼[C ∣ A] ≥ μ ϕ(p) for Pr (A) = p, where ϕ(p) = (p + (1 − p)ln (1 − p))/p, replacing μp/2 (equality holds for the exponential). Second, we pair the variance–mean-difference upper bound E[(Z-Z')_+]≤ Var(Z)/√(3) with the log-concave lower bound Var(Z)/2, both attained in the log-concave family. Substituting these into the reduction yields exact improvements across all four main welfare theorems: (i) for multiplicative valuations (one-sided, π⁺ = 1), a factor in (2.00×, 4.00×] (infimum 2.00× as π⁻ → 0⁺, attaining 4.00× and recovering 1/e at π⁻ = 1); (ii) for affine valuations (one-sided with π⁺ = 1, and two-sided seller- and buyer-proposing), a factor in (1.2247×, 2.4495×] via an exact fractional-quadratic retention function Q(ϕ(π⁻), ρ), further improved at ρ = 0 by a conditional Jensen bound for φ(π^-)<3-2√(2) (i.e., π⁻ ≤ 0.3060, gaining up to 2/√(3)≈ 1.1547×); and (iii) for the random-offerer mechanism, a coupled factorization bound that improves on the dependent-marginal bound by the same ratio function in (√(3/2), √(6)), approaching √(6)≈ 2.449× as π⁻ → 0⁺, ρ → −1⁺ (and as π⁻ = 1, ρ → −1⁺). Each modular lemma is sharp on its own, which does not make the resulting price-of-anarchy bounds jointly sharp. Finally, an explicit exponential–truncated-exponential market shows that our multiplicative lower bound is tight to an exact factor 2 as π⁻ → 0⁺ (with the remaining gap coming from discarded buyer surplus), a truncated-exponential witness refutes the exponential distribution as minimizer of the same-variable tail-to-Gini ratio (certified by exact rational intervals), and the parallelogram family of Durvasula and Roughgarden (Example A.1) bounds the asymptotic gap between our affine lower bound and W_S^-≤(3)/(2)ε by 2√(3) e≈ 9.416× as ρ → −1⁺. Exact rational checks and a Lean 4 formalization of the algebraic inequalities accompany the paper.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| lemons-poa-sharper-constants-reproduction-1.0.1.zip | 182,294 | `d575e4fbcc5e87107c6b366b5bae4fc9fecae79a475092afd7741a3fe11fb985` | [Zenodo](https://zenodo.org/records/25617797/files/lemons-poa-sharper-constants-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_lemons-poa-sharper-constants.pdf](Jung_2026_lemons-poa-sharper-constants.pdf) | 158,484 | `c83f33c0e6deb3266e77a46d2991fb0856c174eec25f46abf73a0048c78ac902` | [Zenodo](https://zenodo.org/records/25617797/files/Jung_2026_lemons-poa-sharper-constants.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `lemons_poa_certificates.lean`: `'LemonsPoACertificates.thm_b6_witness_1_20_neg_9_10' does not depend on any axioms`
- `verify_lemons_poa.py` (-ISB, -ISBO): `LEMONS_POA_PASS checks=13 fails=0 grid=400 affine_gain=[1.2615,2.4495] ro_witness_g2=80:23 e_lo=2.718281 s3_lo=1.732050`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25617797](https://doi.org/10.5281/zenodo.25617797) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25546812](https://doi.org/10.5281/zenodo.25546812) |

## Cite

```bibtex
@misc{jung25546810,
  author = {Jung, Henry Chan},
  title = {Sharper price-of-anarchy constants in markets for lemons},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25617797}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

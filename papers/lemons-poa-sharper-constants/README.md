# Sharper price-of-anarchy constants in markets for lemons

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25773024](https://doi.org/10.5281/zenodo.25773024) · [All versions: 10.5281/zenodo.25546810](https://doi.org/10.5281/zenodo.25546810) · [Zenodo record](https://zenodo.org/records/25773024)

**Keywords:** price of anarchy, markets for lemons, interdependent valuations, convex order, Gini mean difference, log-concave distributions, bilateral trade, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Durvasula and Roughgarden (arXiv:2611.14858v1) establish constant-factor (in signal rarity) price-of-anarchy lower bounds for sequential equilibria in bilateral trade with interdependent valuations and asymmetric information, reducing equilibrium welfare to an auxiliary independent-private-values market. Under their exact admissibility definitions, we tighten each modular inequality in that reduction without adding hypotheses. First, for a nonnegative variable C dominated in convex order by an exponential variable of mean μ, we prove the exact lower-tail bound 𝔼[C ∣ A] ≥ μ ϕ(p) for Pr (A) = p, where ϕ(p) = (p + (1 − p)ln (1 − p))/p, replacing μp/2 (equality holds for the exponential). Second, we pair the variance–mean-difference upper bound E[(Z-Z')_+]≤ Var(Z)/√(3) with the log-concave lower bound Var(Z)/2, both attained in the log-concave family. Substituting these into the reduction yields exact improvements across all four main welfare theorems: (i) for multiplicative valuations (one-sided, π⁺ = 1), a factor in (2.00×, 4.00×] (infimum 2.00× as π⁻ → 0⁺, attaining 4.00× and recovering 1/e at π⁻ = 1); (ii) for affine valuations (one-sided with π⁺ = 1, and two-sided seller- and buyer-proposing), a factor in (1.2247×, 2.4495×] via an exact fractional-quadratic retention function Q(ϕ(π⁻), ρ), further improved at ρ = 0 by a conditional Jensen bound for φ(π^-)<3-2√(2) (in particular for π⁻ ≤ 0.3060, with crossover in (0.3060, 0.3061), gaining up to 2/√(3)≈ 1.1547×); and (iii) for the random-offerer mechanism, a coupled factorization bound that improves on the dependent-marginal bound by the same ratio function in (√(3/2), √(6)], attaining √(6)≈ 2.4495× at π⁻ = 1 for every ρ ∈ (−1, 1] (where Q(1,)=√((1+)/2) for ρ < 1) and approaching √(6) as π⁻ → 0⁺, ρ → −1⁺. Each modular lemma is sharp on its own, which does not make the resulting price-of-anarchy bounds jointly sharp. Finally, an explicit exponential–truncated-exponential market shows that our multiplicative lower bound is tight to an exact factor 2 as π⁻ → 0⁺ (with the remaining gap coming from discarded buyer surplus), a truncated-exponential witness refutes the exponential distribution as minimizer of the same-variable tail-to-Gini ratio (certified by exact rational intervals), and the parallelogram family of Durvasula and Roughgarden (Example A.1) bounds the asymptotic gap between our affine lower bound and W_S^-≤(3)/(2)ε by 2√(3) e≈ 9.416× as ρ → −1⁺. Exact rational checks and a Lean 4 formalization of the algebraic inequalities accompany the paper.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| lemons-poa-sharper-constants-reproduction-1.0.3.zip |  | `693a42764c2d0c89df0488d40d7f4faf4a7b5d80c58abc4d6bfeb7f1d8676d08` | [Zenodo](https://zenodo.org/records/25773024/files/lemons-poa-sharper-constants-reproduction-1.0.3.zip?download=1) |
| Jung_2026_lemons-poa-sharper-constants.pdf |  | `02213d26589266cbdda3fcdee7d27556c6873a513820b7ba48dde146839ac9bf` | [Zenodo](https://zenodo.org/records/25773024/files/Jung_2026_lemons-poa-sharper-constants.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `lemons_poa_certificates.lean`: `'LemonsPoACertificates.thm_b6_witness_1_20_neg_9_10' does not depend on any axioms`
- `verify_lemons_poa.py` (-ISB, -ISBO): `LEMONS_POA_PASS checks=13 fails=0 grid=400 affine_gain=[1.2615,2.4495] ro_witness_g2=80:23 e_lo=2.718281 s3_lo=1.732050`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25773024](https://doi.org/10.5281/zenodo.25773024) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25764880](https://doi.org/10.5281/zenodo.25764880) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25617797](https://doi.org/10.5281/zenodo.25617797) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25546812](https://doi.org/10.5281/zenodo.25546812) |

## Cite

```bibtex
@misc{jung25546810,
  author = {Jung, Henry Chan},
  title = {Sharper price-of-anarchy constants in markets for lemons},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25773024}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

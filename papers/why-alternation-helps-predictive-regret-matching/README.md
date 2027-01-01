# Why alternation helps predictive regret matching: an exact cycle, an exact contraction and a stability criterion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25606540](https://doi.org/10.5281/zenodo.25606540) · [All versions: 10.5281/zenodo.25545563](https://doi.org/10.5281/zenodo.25545563) · [Zenodo record](https://zenodo.org/records/25606540)

**Keywords:** predictive regret matching, Schur-Cohn, zero-sum games, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Predictive regret matching⁺ (PRM⁺, λ = 1) is widely used in equilibrium solvers for two-player zero-sum games, where empirical work has reported markedly stronger last-iterate behavior under alternating updates than under simultaneous updates. On the explicit 4 × 4 zero-sum matrix game A introduced by Nguyen, Anagnostides, Zhang, and Sandholm (arXiv:2611.02521v1, Section 8, Theorem 8.1, Eq. (30)), we prove a complete analytical separation for standard PRM⁺ (λ = 1) from standard zero initialization: (i) under simultaneous PRM⁺ the cumulative regrets of the three active actions never truncate (the prediction vectors truncate one of them at every step of the limit cycle), preserving |^(t)|_1 5/2 for all t ≥ 2, and converges geometrically to a period-6 limit cycle determined by the quartic (irreducible over ℚ, as it is irreducible mod 11) 28z⁴ − 60z³ + 90z² − 52z + 9 = 0, with liminf_(t → ∞)Gap = 2(1 − 2z^(*)) ∈ (0.759950, 0.759951) and limsup_(t → ∞)Gap = 2y^(*) ∈ (1.334447, 1.334448); (ii) under alternating PRM⁺, on the three active actions neither the regrets nor the predictions ever truncate for t ≥ 2 and the trajectory converges geometrically to the unique Nash equilibrium (13,13,13,0) via an exact complex linear contraction trap (). To explain why alternation stabilizes predictive regret matching, we derive the exact local stability criteria in 3-action Rock–Paper–Scissors for all λ ≥ 0: simultaneous PRM_(λ)⁺ is linearly stable (at frozen scale R) iff λ > 1/2 and R=||_1 > λ√(3(2λ+1)/(2λ-1)), whereas alternating PRM_(λ)⁺ is linearly stable (at frozen scale R) iff λ > 0 and R > (√(3))/(2)(1+2λ), with a strictly positive squared-threshold gap 3(2λ + 1)/(4(2λ − 1)) for every λ > 1/2 (). At R = 5/2, simultaneous PRM_(λ)⁺ is strictly locally unstable for every λ ≥ 0, with global minimum threshold at λ^*=φ/2=(1+√(5))/4, while at the alternating threshold the critical eigenvalue is exactly μ = −1 and induces a λ-independent quadratic norm pump +3√(3)|_t|_2^2>0 (Propositions and). Finally, we extend the simultaneous non-convergence proof on A from λ = 1/2 to the entire continuum λ ∈ [0, 1/2], establishing liminf_t→∞Gap≥ 1/√(3) (). Within the prior works reviewed below, we did not find an analytical separation for standard PRM⁺ (λ = 1) on or this exact R-threshold Schur–Cohn dichotomy.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| why-alternation-helps-predictive-regret-matching-reproduction-1.0.3.zip |  | `37736ad98fa3c46398477fc54a5b0044e941227e1fdde16dfda0b56107fdbafd` | [Zenodo](https://zenodo.org/records/25606540/files/why-alternation-helps-predictive-regret-matching-reproduction-1.0.3.zip?download=1) |
| Jung_2026_why-alternation-helps-predictive-regret-matching.pdf |  | `bcc637d91988dc37ecda9325d1aecdf47eb85946b1ef5bbaafa2ef045e879325` | [Zenodo](https://zenodo.org/records/25606540/files/Jung_2026_why-alternation-helps-predictive-regret-matching.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_prm_separation.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_prm_separation.py` (-ISB, -ISBO): `COMPANION_SOS_AND_JURY: 80/80 SOS at R=5/2 (min at phi/2) & 30/30 Jury identity+interior sample PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25606540](https://doi.org/10.5281/zenodo.25606540) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25585773](https://doi.org/10.5281/zenodo.25585773) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25545564](https://doi.org/10.5281/zenodo.25545564) |

## Cite

```bibtex
@misc{jung25545563,
  author = {Jung, Henry Chan},
  title = {Why alternation helps predictive regret matching: an exact cycle, an exact contraction and a stability criterion},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25606540}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

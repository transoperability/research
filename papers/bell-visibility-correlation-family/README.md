# One Visibility Number Does Not Decide a Bell Violation: Phase Damping and a Correlation Family

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25535433](https://doi.org/10.5281/zenodo.25535433) · [All versions: 10.5281/zenodo.25535432](https://doi.org/10.5281/zenodo.25535432) · [Zenodo record](https://zenodo.org/records/25535433)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, phase damping, correlation family, one visibility number does not decide a bell violation phase damping and a correlation family, Bell inequality, CHSH, quantum nonlocality

## Abstract

A common shorthand for noisy two-qubit states asserts that a Bell–CHSH inequality is violated when visibility satisfies V² > 1/2. That threshold holds for isotropic depolarizing noise, where all three singular values of the correlation matrix shrink uniformly, but it does not serve as a general decoherence boundary. Using the necessary and sufficient Horodecki criterion M(ρ) = S_(max)²(ρ)/4 = u₁ + u₂ > 1, where u₁ ≥ u₂ ≥ u₃ are the eigenvalues of T^(⊤)T, we document two exact, elementary results. For a phase-damped Bell state _pd(v) = (1+v)/(2)|^+^+| + (1-v)/(2)|^-^-| with 0 ≤ v ≤ 1, we have M(ρ_(pd)(v)) = 1 + v², so every v > 0 violates CHSH; at v = 1/2, M = 5/4 > 1 whereas the isotropic formula yields 2v² = 1/2 < 1. Second, for the mathematical correlation-interpolating family ρ_(t) = tρ + (1 − t)ρ_(A) ⊗ ρ_(B) built from a pure Schmidt state |ψ = √(p)|00 + √(1-p)|11 with q = 4p(1 − p) ∈ [0, 1], the midpoint t = 1/2 reproduces the half-strength correlator (⟨AB⟩ + ⟨A⟩⟨B⟩)/2 used in disturbance-free measurement analysis. We prove the exact identity M(t) − 1 = q[t² − 2(1 − t) + (1 − t)²q], yielding the unique violation threshold t^*(q) = (q - 1 + √(3 - q))/(1 + q) for q > 0, with strictly no violation at t = 1/2. For a stylized dimensionless trade-off objective U(t) = max (0, M(t) − 1) − c(t − 1/2) on [1/2, 1] with c > 0, convexity forces every maximizer to the endpoints t = 1/2 or t = 1. Intermediate t is analyzed strictly as a mathematical family rather than as a physical law for finite measurement strength. All algebraic claims are accompanied by a pure exact-rational verifier checking 10,100 spectral identities, 100 midpoint evaluations, 1,200 objective instances, and the 16 deterministic local hidden-variable strategies.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bell-visibility-correlation-family-reproduction-1.0.0.zip |  | `338607d6b03c968a9531e93aec6771c1220f1ed7e3f27a875481983ccdc3f5d0` | [Zenodo](https://zenodo.org/records/25535433/files/bell-visibility-correlation-family-reproduction-1.0.0.zip?download=1) |
| Jung_2026_bell-visibility-correlation-family.pdf |  | `04cf80cbf935159c6c91d83aa3df5d72c225e5e116d657bea3d352bdef0b2d3c` | [Zenodo](https://zenodo.org/records/25535433/files/Jung_2026_bell-visibility-correlation-family.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_bell_visibility.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_bell_visibility.py` (-ISB, -ISBO): `PASS negative=False phase_damped=5/4 isotropic=1/2 spectral_checked=10100 midpoint_checked=100 cost_checked=1200 lhv_str`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25535433](https://doi.org/10.5281/zenodo.25535433) |

## Cite

```bibtex
@misc{jung25535432,
  author = {Jung, Henry Chan},
  title = {One Visibility Number Does Not Decide a Bell Violation: Phase Damping and a Correlation Family},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25535433}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

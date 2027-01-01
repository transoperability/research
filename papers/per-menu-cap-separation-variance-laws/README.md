# Per-menu cap separation and variance laws in late-choice multi-agent auditing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25842281](https://doi.org/10.5281/zenodo.25842281) · [All versions: 10.5281/zenodo.25842280](https://doi.org/10.5281/zenodo.25842280) · [Zenodo record](https://zenodo.org/records/25842281)

**Keywords:** multi-agent auditing, late choice, mutual information, Turan density, B2AGI, Transoperability, Theory of Transoperability, ToT, per-menu information cap, hypergraph variance

## Abstract

We resolve the three mathematical open problems posed in Section 7 of He and Yu (arXiv:2612.46244v1) on late-choice randomized multi-agent auditing, leaving operational live waiver checks outside mathematical scope. First, we prove a strict separation between per-menu information caps A_(K)^(per, U)(L) and average time-sharing A_(K)(L) via variance–coverage tension at (d, h, b, K) = (6, 2, 3, 5): exhausting all 3,003 labeled 5-edge graphs (15 isomorphism classes) shows M₁ = C₄ + K₂ uniquely minimizes variance (4/275) while M₂ = K₃ + P₃ uniquely maximizes full-disclosure escape (17/20), yielding A₅(L_(mid)) − A₅^(per, U)(L_(mid)) ≥ 128,312,234/10¹⁵ > 1.283 × 10⁻⁷. Second, we prove exact finite-d convexity of joint escape probabilities G_(j) = C(d − 2h + j, b)/C(d, b) and derive the universal overlapping-menu variance lower bound (an exact identity for h = 2, minimized by uniformly weighted Δ-regular simple graphs, with critical-window transfer for every fixed constant Δ ≥ 2). Third, we characterize the rare-event covering geometry q_(K) = A_(K)(∞) in the critical scaling window Km = Θ(1), m → 0 using Harris’s FKG inequality, Turán’s theorem, and Goodman’s bound.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| per-menu-cap-separation-variance-laws-reproduction-1.0.0.zip |  | `6243ee5adcc75ad56b47e42da3984e32726396fb3c5589af8af2f1f30afe7763` | [Zenodo](https://zenodo.org/records/25842281/files/per-menu-cap-separation-variance-laws-reproduction-1.0.0.zip?download=1) |
| Jung_2026_per-menu-cap-separation-variance-laws.pdf |  | `d483120adb0bdbc3f7ab856bc49bdf603086d672bb120a4cb9db32a603023806` | [Zenodo](https://zenodo.org/records/25842281/files/Jung_2026_per-menu-cap-separation-variance-laws.pdf?download=1) |

## Machine check before release

- `verify_late_choice_auditing.py` (-ISB, -ISBO): `VERDICT=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25842281](https://doi.org/10.5281/zenodo.25842281) |

## Cite

```bibtex
@misc{jung25842280,
  author = {Jung, Henry Chan},
  title = {Per-menu cap separation and variance laws in late-choice multi-agent auditing},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25842281}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

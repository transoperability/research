# Exact Hopf Threshold and Oscillation-Suppressing Dosing Control in a Bioaugmented Remediation Model at the Table 3 Values

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25626474](https://doi.org/10.5281/zenodo.25626474) · [All versions: 10.5281/zenodo.25615732](https://doi.org/10.5281/zenodo.25615732) · [Zenodo record](https://zenodo.org/records/25626474)

**Keywords:** Hopf bifurcation, Routh-Hurwitz criterion, Sturm sequences, interval arithmetic, bioaugmented remediation, dosing control, Lyapunov coefficient, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Krishnan, Parthasarathy, and Seshaiyer (arXiv:2612.12998v1, 2026) model bioaugmented remediation as an environmentally transmitted infection (dimensionless system (2.5a)–(2.5e)) and observe a stability change across toxicity scales (leaving a Hopf bifurcation to future work, §7) and oscillation removal under constant dosing u = 0.3125 below the clearing threshold (§4.3). At the Table 3 values assumed in that paper, with common toxicity scaling factor σ > 0 on (b_(P), b_(C)) and constant dosing rate u ≥ 0, we establish two exact bifurcation results via Routh–Hurwitz determinants, Sturm counts, and outward-rounded rational interval arithmetic. First, along the entire endemic branch σ > 1/ℛ₀ = 638/17005 at u = 0, stability changes exactly once, at a supercritical Hopf threshold σ_(H) ∈ (0.6379458222, 0.6379458226) (ω² ≈ 0.069140, d Re ν/dσ ≈ 0.076988 > 0, Re c₁ ∈ (−2.7262, −2.7261)). Second, at σ = 1, there is exactly one Hopf dosing threshold u_(H) ∈ (0.1982409085, 0.1982409086)—roughly 36.6% of the clearing dose u_(crit) ∈ (0.5423192948, 0.5423192949), a root of 31200u² − 47100u + 16367 = 0—which is also supercritical (Re c₁ ∈ (−11.8970, −11.8969)). Periodic orbits are proved only locally near σ_(H) and u_(H); the large-amplitude orbit at σ = 1 remains numerical. All claims apply strictly to the assumed Table 3 parameters, with no field-efficacy claim.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_bioaugmentation-hopf-dosing.pdf |  | `638728d78a6d98c40315c96edfc117474819cc1d3c57314780330f4d8b9dd9f5` | [Zenodo](https://zenodo.org/records/25626474/files/Jung_2026_bioaugmentation-hopf-dosing.pdf?download=1) |
| bioaugmentation-hopf-dosing-reproduction-1.0.1.zip |  | `85c8720f2e83a09d828291e720d84ef12e4bae25a8375eb6c4665128033c033f` | [Zenodo](https://zenodo.org/records/25626474/files/bioaugmentation-hopf-dosing-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`BioaugmentationHopf.lean`, `BioaugmentationHopf.out`, `README.md`, `SHA256SUMS`, `bioaugmentation-hopf-dosing-1.0.1.tex`, `check_independent_hopf.out`, `check_independent_hopf.py`, `hopf_bracket_verifier.out`, `hopf_bracket_verifier.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BioaugmentationHopf.lean`: `'BioaugmentationHopf.thm4_zero_axiom_table3_table6_benchmarks' does not depend on any axioms`
- `check_independent_hopf.py` (-ISB, -ISBO): `RESULT PASS`
- `hopf_bracket_verifier.py` (-ISB, -ISBO): `PROSE_LOCK_SCOPE: arXiv:2612.12998v1 [q-bio.PE] (Krishnan-Parthasarathy-Seshaiyer 2026); THM1 Euler elasticity conservat`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626474](https://doi.org/10.5281/zenodo.25626474) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615733](https://doi.org/10.5281/zenodo.25615733) |

## Cite

```bibtex
@misc{jung25615732,
  author = {Jung, Henry Chan},
  title = {Exact Hopf Threshold and Oscillation-Suppressing Dosing Control in a Bioaugmented Remediation Model at the Table 3 Values},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626474}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

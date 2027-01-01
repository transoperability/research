# Analytical Theory of Multiphase Chiral Deracemization, Discrete Wet–Dry Sign-Reversal, and Open-Flow 6-State Uniqueness in the Models of Jia, Gong, and Wu

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25669869](https://doi.org/10.5281/zenodo.25669869) · [All versions: 10.5281/zenodo.25604390](https://doi.org/10.5281/zenodo.25604390) · [Zenodo record](https://zenodo.org/records/25669869)

**Keywords:** chiral amplification, deracemization, wet-dry cycling, Soai reaction, Kagan dimer reservoir, nonlinear dynamics, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building directly on the three-channel conservation framework of Jia, Gong, and Wu (arXiv:2611.10725v2, November 2026), we derive exact closed-form reductions for all three multiphase chiral-amplification regimes of Jia, Gong, and Wu. The underlying cleared-denominator polynomial identities and sign lemmas are formalized in pure-Init Lean 4 (12 lemmas; the analytic steps—ODE invariance, convergence, existence by continuity, the exponential inequality, and the α → ∞ limit—are proved or sketched in the text and are not part of the Lean formalization, and Lean was not re-run in the current build container), and the numerical brackets and finite-grid checks are verified in zero-float pure-Fraction Python arithmetic (477/477 checks, adversarial rejection 3/3). First, for the ungated variant (ε = 0, no gate on β_(asym)) of the 4-state solid-phase deracemization ODE (Regime II), we exhibit a 3D positively invariant trapping prism 𝒫₊, prove a zero-threshold racemic saddle with sharp eigenvalue bracket (AC)/(A+B) < λ_+ < (AC)/(A+B-C), identify a supercritical instability wall at β_(asym) = S₀/c_(eq) in the ungated variant, and factor the full 4 × 4 homochiral spectrum, whose ϕ_(s)-direction eigenvalue H = 2C satisfies H > 2λ₊ and is the slowest nonzero mode on the benchmark. Second, for discrete wet–dry cycling, we derive the exact single-parameter odds multiplier O(u_(n + 1))/O(u_(n)) = [(1 − ρ)² − ρ²u_(n)²]⁻¹, establish the physical invariance wall ρ ≤ 1/2 and an all-N geometric sandwich, and prove a continuum sign-reversal theorem: for every ρ ∈ (0, 1/2), the integrated continuum law of Jia, Gong, and Wu (Eqs. (15)–(17)) satisfies 1 − 2ρ < e^(−2ρ/(1 − ρ)) < (1 − ρ)², so it overestimates early enrichment and strictly underestimates late-stage enrichment past the unique explicit crossover u_*() = ^-1(1-)^2 - e^-2/(1-) ∈ (0,1). Third, for the 6-state open-flow evaporative autocatalytic network (Regime III), building on the Bernoulli threshold of Jia, Gong, and Wu (Eqs. (19)–(20), α_(crit)² = 1800/533 on the benchmark), we show the threshold is invariant to homochiral dimerization rates, establish existence and uniqueness of the L-majority chiral steady state (with mirror D-majority state by symmetry) via an exact denominator factorization, prove the universal Kagan reservoir inequality ee_(monomer)^(*) < ee_(chiral)^(*) < ee_(dimer)^(*), and verify the non-monotone evaporation yield collapse paradox: Y_(hom)^(*)(11) ∈ (0.851, 0.853) > Y_(hom)^(*)(6) ∈ (0.818, 0.820) > Y_(hom)^(*)(50) ∈ (0.680, 0.682) > Y_(hom)^(*)(∞) ∈ (0.035, 0.036).

Open question. Global Lyapunov function for Regime II beyond 𝒫₊: Can the monotone coordinates (ϕ_(s), Δ_(tot)) be lifted to a strict analytical Lyapunov function covering initial conditions with S₀/c_(eq) ≤ β_(asym), and can the LaSalle convergence sketch inside 𝒫₊ be completed unconditionally?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multiphase-chiral-deracemization-reproduction-1.0.4.zip |  | `876972d0953cc44ce50475172a2731f747d5a4a2d60f07b6ab3eeae06e4a3349` | [Zenodo](https://zenodo.org/records/25669869/files/multiphase-chiral-deracemization-reproduction-1.0.4.zip?download=1) |
| Jung_2026_multiphase-chiral-deracemization.pdf |  | `be317d0f42187562118b22a413d431e5cc441b943a68203da4087d3751692906` | [Zenodo](https://zenodo.org/records/25669869/files/Jung_2026_multiphase-chiral-deracemization.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `MultiphaseChiralDeracemizationAndWetDryAddendum.lean`: ` Quot.sound]`
- `SoaiRiboExactYieldAndBifurcation.lean`: `compiled, no output`
- `verify_soai_ribo_exact.c` (-O0, -O3): `C_VERIFY_STATUS=PASS checks=6 fails=0`
- `verify_multiphase_chiral_deracemization_and_wetdry_addendum.py` (-ISB, -ISBO): `VERIFICATION_STATUS=PASS checks=477 expected=477`
- `verify_soai_ribo_exact.py` (-ISB, -ISBO): `PY_VERIFY_STATUS=PASS pos=4_4 neg=3_3 checks=7_7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25669869](https://doi.org/10.5281/zenodo.25669869) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25642910](https://doi.org/10.5281/zenodo.25642910) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25604391](https://doi.org/10.5281/zenodo.25604391) |

## Cite

```bibtex
@misc{jung25604390,
  author = {Jung, Henry Chan},
  title = {Analytical Theory of Multiphase Chiral Deracemization, Discrete Wet–Dry Sign-Reversal, and Open-Flow 6-State Uniqueness in the Models of Jia, Gong, and Wu},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25669869}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

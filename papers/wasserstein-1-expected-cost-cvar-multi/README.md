# Wasserstein-1 Expected-Cost, CVaR, and Multi-Candidate Scenario Risk Certification

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25824802](https://doi.org/10.5281/zenodo.25824802) · [All versions: 10.5281/zenodo.25824801](https://doi.org/10.5281/zenodo.25824801) · [Zenodo record](https://zenodo.org/records/25824802)

**Keywords:** scenario optimization, Wasserstein-1 distributional shift, conditional value-at-risk, simultaneous risk certification, non-nested candidate selection, extreme Venn-atom law, B2AGI, Transoperability, Theory of Transoperability, ToT, extremal Venn-atom law

## Abstract

We extend Giuseppe C. Calafiore’s simultaneous scenario risk certification framework (arXiv:2612.41884v1; arXiv subjects math.OC, eess.SY, math.ST, stat.ML) to address two open directions posed in its unnumbered concluding paragraph (Section 7, line 757): expected cost and Conditional Value-at-Risk (CVaR_(α)) under Wasserstein-1 distributional shift W₁(P, Q) ≤ μ, and simultaneous certification across m ≥ 2 non-nested candidate decisions. We establish four exact results: (1) necessity of metric sensitivity and an exact simultaneous bounded L-Lipschitz CVaR_(α) bound C_Lip(α,μ) with full attainment and edge-case classification; (2) a universal 1D λ-Lipschitz upper envelope φ_(τ, λ) giving exact geodesic strong duality for arbitrary bounded nonincreasing distance-profile losses ℓ(x, z) = ψ(D_(x)(z)), reducing identically to Calafiore’s Theorem 4(a) at ψ(r) = 1_({r = 0}), α = 1, and strictly beating naive level-wise integration (9/8 < 4/3, gap 5/24); (3) the exact finite-sample extremal law Φ_(m, N)(ε) for m non-nested failure sets with mε ≤ 1, distinguishing strict disjointness uniqueness for N ≥ m from the exact equality classification for 1 ≤ N < m, together with simultaneous post-sample selection certification (not design-time optimization) via weighted confidence shares; and (4) an exact slack-sorted convex-scenario algorithm evaluating a fixed (τ, λ) integral in O(N + K) operations and minimizing over O((N + K)²) candidate vertices. Finite-sample and rational checks are verified by an accompanying integer-only Python script, a float-free ISO C99 program, and a pure-Init Lean 4 file.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| wasserstein-1-expected-cost-cvar-multi-reproduction-1.0.0.zip |  | `cb2234b92f62522c2b26e711e717f3197fc912032628dab5c287a78f0c6f9c56` | [Zenodo](https://zenodo.org/records/25824802/files/wasserstein-1-expected-cost-cvar-multi-reproduction-1.0.0.zip?download=1) |
| Jung_2026_wasserstein-1-expected-cost-cvar-multi.pdf |  | `c012b85e33d673573991ec2ac333a81200e593fcaab42c0608671890616b1ee2` | [Zenodo](https://zenodo.org/records/25824802/files/Jung_2026_wasserstein-1-expected-cost-cvar-multi.pdf?download=1) |

## Machine check before release

- `verify_scenario_cvar_multicandidate.c` (-O0, -O3): `PASS_ALL: T1_LIP_CVAR=12/12 T2_TRIANGLE=720/720 T2_SEPARATION=9/8<4/3(gap=5/24) T2_PRIMAL_DUAL=20/20 T2_CALAFIORE_RED=8/`
- `verify_scenario_cvar_multicandidate.lean`: `'CalafioreCVaRMultiCandidate.multi_candidate_budget_split_sound' depends on axioms: [propext, Quot.sound]`
- `verify_scenario_cvar_multicandidate.py` (-ISB, -ISBO): `PASS_ALL: T1_LIP_CVAR=12/12 T2_TRIANGLE=720/720 T2_SEPARATION=9/8<4/3(gap=5/24) T2_PRIMAL_DUAL=20/20 T2_CALAFIORE_RED=8/`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25824802](https://doi.org/10.5281/zenodo.25824802) |

## Cite

```bibtex
@misc{jung25824801,
  author = {Jung, Henry Chan},
  title = {Wasserstein-1 Expected-Cost, CVaR, and Multi-Candidate Scenario Risk Certification},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25824802}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

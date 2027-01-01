# Odds-Ratio Unimodality and Sharp Boundaries for Post-Calibration Conformal Re-optimization

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25843575](https://doi.org/10.5281/zenodo.25843575) · [All versions: 10.5281/zenodo.25843574](https://doi.org/10.5281/zenodo.25843574) · [Zenodo record](https://zenodo.org/records/25843575)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, conformal calibration, post-calibration re-optimization, odds-ratio unimodality, minimax risk, exact rational verification

## Abstract

We establish exact finite-sample characterizations and sharp regime boundaries for the post-calibration conformal re-optimization framework introduced by Xu et al. (arXiv:2612.49050v1, December 30, 2026). First, via the odds-ratio substitution t = p/(1 − p), we prove unimodality of (1 − p)Pr (Bin(n, p) ≥ r) with a unique positive stationary point t_(n, r)^(*), yield closed-form values at r ∈ {1, n − 1, n}, prove universal upper compatibility β_(n, r) < r/(n + 1) for all 2r ≥ n + 1 with explicit even/odd parity cases, prove universal lower necessity β_(n, r) > r/(n + 1) for all 3r ≤ n + 1 plus an analytic Cantelli extension into (1/3, 1/2), and separate exact integer odds-ratio bisection inside the remaining transition band. Second, strictly for consecutive rank windows L = (r, …, r + s) (excluding non-consecutive gaps ≥ 2), we prove an exact closed-form minimax risk C_(L) and top-rank penalty ratio r^(r)/Γ(r + 1), explicitly distinguishing the b = 1 tie from strict b ≥ 2 dominance at the endpoint. Third, we classify two-score versus three-score sample-size thresholds across four interior-versus-boundary regimes, separating attainable H > a from boundary a = 𝒮_(max) and quantifying the three-score t = d variant (n ≥ r + 2). Fourth, we identify C_(1/2) as the unique real root of the irreducible cubic 2c³ − 7c² + 26c − 2 = 0, prove strict monotonicity and convexity of C_(γ)/γ via a positive-coefficient series, derive the lower limit constant C₀^(′) ≈ 0.144767 from 2x(1 + ln x) = 1, and establish γ C_0' < C_γ ≤ γ(3-2√(2)) on (0, 1). A standalone pure-integer Python verifier checks every finite-sample inequality, exhaustive enumeration, and algebraic bracket deterministically under strict flags.

Open question. Open: (1) Does r^(*)(n)/n inside the transition band α ∈ (1/3, 1/2) admit a closed-form asymptotic expansion beyond the analytic Cantelli curve and exact integer bisection? (2) What is the exact minimax risk formula for non-consecutive rank subsets with internal gap ≥ 2? (3) Can the rational Young cores currently verified at γ ∈ {1/2, 1/3} be extended to general rational γ = p/q ∈ (0, 1)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_odds-ratio-unimodality-sharp-boundaries-post.pdf |  | `af590262466683139aae23553413d265ed0715d2269827336a17e96d5c543c25` | [Zenodo](https://zenodo.org/records/25843575/files/Jung_2026_odds-ratio-unimodality-sharp-boundaries-post.pdf?download=1) |
| odds-ratio-unimodality-sharp-boundaries-post-reproduction-1.0.0.zip |  | `e3a24df4d00adce43ab30a1e58c91ac459a625d2de71c8683477aeca52153589` | [Zenodo](https://zenodo.org/records/25843575/files/odds-ratio-unimodality-sharp-boundaries-post-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_xu_2612_49050_conformal_reopt.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_ALPHA_PKG_382`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25843575](https://doi.org/10.5281/zenodo.25843575) |

## Cite

```bibtex
@misc{jung25843574,
  author = {Jung, Henry Chan},
  title = {Odds-Ratio Unimodality and Sharp Boundaries for Post-Calibration Conformal Re-optimization},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25843575}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Minimax trace bounds from two-setting Lyapunov observations

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25826870](https://doi.org/10.5281/zenodo.25826870) · [All versions: 10.5281/zenodo.25826869](https://doi.org/10.5281/zenodo.25826869) · [Zenodo record](https://zenodo.org/records/25826870)

**Keywords:** Lyapunov equation, minimax estimation, identifiability, reaction-diffusion, B2AGI, Transoperability, Theory of Transoperability, ToT, reaction-diffusion.\medskip

## Abstract

We determine exact minimax absolute-error radii and sufficient conditions for estimating the trace tr H of a real positive-stable operator H ∈ ℝ^(n × n) under an active two-setting Lyapunov contract: HC_(i) + C_(i)H^(⊤) = F_(i) ≽ fI for i ∈ {0, 1} with ∥H∥₂ ≤ b, ∥F₁ − F₀∥₂ ≤ K, exact common F₀ = G and C₁, and a shared noisy observation Y₀ within Schatten-p radius an^(1/p) of C₀. First, at (b, f, K, a) = (4, 1, 1, 9/64), we prove that the exact minimax radius is 6n/5 for every finite dimension n ≥ 1, matching the isotropic witness even when nonnormal matrices are allowed. Second, for normalized parameters k = K/f > 0, 1 ≤ u ≤ 1 + k, s = u + k, and w = 4ba/f = u(s − 1), we prove that checking the single concave quadratic test q(g)=-g+2√(ug)(s-1)+u^2-u-k^2≥ 0 at the two endpoints g ∈ {1, 1 + k} suffices to certify the exact minimax radius nb(1 − 1/s)/2 for all n ≥ 1 (yielding 54/29 at k = 1/4, u = 6/5, n = 3, b = 4), and give a three-axis counterexample showing that the relaxed two-average formulation cannot close the interior k = 1/10, u = 21/20. Third, for the centered Gramians of any real positive-stable contraction J, we prove the universal lower bound L≥(4)/(3)E on the small-a branch 1 ≤ a ≤ 7/5 (and record the algebraic sketch for a ≥ 7/5, pending independent verification), giving exact anchored pair diameter n(1 − 1/s) at A = I. Fourth, exploiting target slack weakens the rotation-absorption condition to extend the uniform sufficient band to k ≤ 5/16 (ℓ = 5/7, h = 15/16, u ≤ 21/20), and a rank-only pure trace bound closes fast-to-slow mixing whenever the unit-eigenspace fraction satisfies d/n ≥ (u − 1)/(us − 1). Pure-rational Python verification (fractions.Fraction, zero external dependencies) and an independent ISO C99 exact integer cross-check certify all algebraic identities, finite witnesses, and negative controls.

Open question. Can the large-a branch (a ≥ 7/5) of Proposition (in the paper) be given a shorter, independently refereed proof—and does the fast-to-slow cross-block constraint ∥F − F^(′)∥₂ ≤ 2k close the remaining regime d/n < (u − 1)/(us − 1) when T is indefinite? Start here. Reproduce all four certified checks (including the n = 5, d = 1 rank-only control) by running python3 -I -B on verification/verify_trace_lyapunov_exact.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| trace-lyapunov-minimax-reproduction-1.0.0.zip |  | `d2f4c136ce2bf870103e003bf482dd6c0f71b659cdf5238e652b661db81217f3` | [Zenodo](https://zenodo.org/records/25826870/files/trace-lyapunov-minimax-reproduction-1.0.0.zip?download=1) |
| Jung_2026_trace-lyapunov-minimax.pdf |  | `dbd6cb4cf89f47e2718bc544385a7e5644195826341f48764d69a79e087e2441` | [Zenodo](https://zenodo.org/records/25826870/files/Jung_2026_trace-lyapunov-minimax.pdf?download=1) |

## Machine check before release

- `check_trace_exact.c` (-O0, -O3): `C99_EXACT_CROSSCHECK_PASS`
- `verify_trace_lyapunov_exact.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25826870](https://doi.org/10.5281/zenodo.25826870) |

## Cite

```bibtex
@misc{jung25826869,
  author = {Jung, Henry Chan},
  title = {Minimax trace bounds from two-setting Lyapunov observations},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25826870}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

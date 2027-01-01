# A Sharp Three-Node Bound for Higher Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25820704](https://doi.org/10.5281/zenodo.25820704) · [All versions: 10.5281/zenodo.24898672](https://doi.org/10.5281/zenodo.24898672) · [Zenodo record](https://zenodo.org/records/25820704) · [한국어](README_KO.md)

**Keywords:** moment bounds, Markov-Krein, Gauss-Lobatto quadrature, Gauss-Radau quadrature, B2AGI, Transoperability, Theory of Transoperability, ToT, Markov--Krein, Gauss--Lobatto quadrature, Gauss--Radau quadrature

## Abstract

A probability law X on [0, M] with prescribed moments (m₁, m₂, m₃) admits a two-sided envelope for expectations 𝔼[f(X)] of functions with f⁽⁴⁾ ≥ 0, proved simultaneously sharp (Theorem 3) via extremal laws. These envelopes are the low-order explicit cases of the classical Markov–Krein / Chebyshev–Markov–Stieltjes theory of principal representations. What we make explicit here are the closed-form rational formulas in (m₁, m₂, m₃, M) for the three-node Gauss–Lobatto law attaining the upper bound, the complementary two-node Gaussian law attaining the lower bound via an orthogonal quadratic and rational moment recurrence, the degenerate endpoint and Dirac classification, exact envelope-width and gap identities (including U₄ − L₄ = −Dπ₂(u) and the resulting bound on the gap for 0 ≤ f⁽⁴⁾ ≤ K), and the complementary three-node Left and Right Gauss–Radau laws for four prescribed moments (m₁, m₂, m₃, m₄) and fifth-order convex functions (f⁽⁵⁾ ≥ 0, simultaneously sharp by Theorem 6), together with the closed-form endpoint mass α₀ = (m₂ − p₁m₁ + p₀)/p₀. Pure-rational arithmetic (fractions.Fraction, zero float literals, zero assert, zero / or // operators) verifies on the tested rational grid all identities, gap formulas, nonnegativity conditions, and both envelopes across 210 finite distributions (1,260 + 1,050 upper and 1,260 + 1,050 lower moment checks, plus a negative control and fail-closed CLI).

Open question. Closed-form fifth-order envelope width (main question). In analogy with U₄ − L₄ = −Dπ₂(u) in Corollary (in the paper), does the fifth-order Gauss–Radau envelope width R₅ − L₅ factor into a single rational product of π_(2, L), its reflected counterpart π̃_(2, L), and the first two moments without computing any roots r̃_(i)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-three-node-higher-moments-reproduction-1.0.4.zip |  | `a0a1359bf0c184b132e60f7298cc3fce396fe894a0ec3d056271ab75df9383c4` | [Zenodo](https://zenodo.org/records/25820704/files/sharp-three-node-higher-moments-reproduction-1.0.4.zip?download=1) |
| Jung_2026_sharp-three-node-higher-moments.pdf |  | `a89111628d577e9a00ff18f260ea483f615a669aed958cb2fcade8a1bb8c3dff` | [Zenodo](https://zenodo.org/records/25820704/files/Jung_2026_sharp-three-node-higher-moments.pdf?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `THREE_NODE_MOMENTS_PASS laws=210 upper4=1260 lower4=1260 upper5=1050 lower5=1050 endpoint=15 interior=195 dirac=15 radau`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25820704](https://doi.org/10.5281/zenodo.25820704) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25659133](https://doi.org/10.5281/zenodo.25659133) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24984496](https://doi.org/10.5281/zenodo.24984496) |

## Cite

```bibtex
@misc{jung24898672,
  author = {Jung, Henry Chan},
  title = {A Sharp Three-Node Bound for Higher Moments},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820704}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

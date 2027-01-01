# Finite-n and Single-Item Bounds for Hyperbolic Budget Clinching

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-28 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25699598](https://doi.org/10.5281/zenodo.25699598) · [All versions: 10.5281/zenodo.25621263](https://doi.org/10.5281/zenodo.25621263) · [Zenodo record](https://zenodo.org/records/25699598)

**Keywords:** budgeted position auctions, hyperbolic budget clinching, approximation ratio, linear programming, interval arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Ha (arXiv:2612.39433v1) introduced hyperbolic budget clinching H_(f^(*)) for position auctions with a common public budget B and non-negative payments, proving an approximation ratio of at most e/(e − 1) against the envy-free benchmark EFO^(W), showing that f^(*) uniquely maximizes a relaxed bound Φ, and exhibiting an instance showing H_(f^(*)) cannot beat 1.56998…. We record four scoped results; algebraic identities, interval bounds, and LP dual certificates are verified in exact rational and interval arithmetic in verification/check_independent_hbc.py: (1) a finite-n prefix-average sharpening of Ha’s Lemma 2.1 proved directly from properties (F1)–(F4) under the variational relaxed bound Φ_(γ)(f) = inf {∫₀^(∞)f(α)e^(−z(α)) dα: z ≥ 0, ∫₀^(∞)z(α) dα ≤ γ} with γ_(n) = 1 − 1/n, giving the exact value Φ_(γ_(n))(f^(*)) = T/(T + b) + ln ((A + b)/(T + b)) (where h(T) = T − bln (1 + T/b) = γ_(n); at n = 2 the unmodified ratio bound sharpens from 1.30849 to 1.27983), the tangent corollary (1 − 1/e + (e − 2)/(ne))⁻¹, and the tuned density f_(n)^(*)(α) = 1/(γ_(n)(α + b_(n))) yielding γ_(n)/(1 − e^(−γ_(n))) (optimal for Φ_(γ_(n)) only; at n = 20 the tuned bound is 1.54911); (2) an explicit position-weight instance family w = (1, c, …, c, 0) generalizing Ha’s Proposition 3.2, with closed-form threshold derivation and strict convexity of I(c) certifying a unique minimizer c^(*) ∈ (0.4707, 0.4708) (1/I(c^(*)) ≈ 1.5709639; at c = 0.4705, H_(f^(*)) cannot beat 1.570963); (3) a single-item linear-programming lower bound showing that for every n ≥ 2, every IC, IR, BR single-item mechanism with non-negative payments has worst-case ratio at least 1.1018501 against EFO^(W) (for n = 2 and w = (1, 1), giving both bidders one unit at price 0 is IC, IR, BR with non-negative payments and attains EFO^(W), so the bound does not extend to every weight vector); and (4) a conditional remark on an 8-curve family giving conditional ratio at least 3,000,000/1,951,613 ≈ 1.537190 for unit-mean virtual-budget distributions (and conditionally capped at 1.537253). Clinching outcomes for the β > 0 curves in Section 5 remain hand derivations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| hyperbolic-budget-clinching-reproduction-1.0.3.zip |  | `2313d65efc22d7bfd904e0b62609b3e5df3a0cc772853406ac5ab786c25403c3` | [Zenodo](https://zenodo.org/records/25699598/files/hyperbolic-budget-clinching-reproduction-1.0.3.zip?download=1) |
| Jung_2026_hyperbolic-budget-clinching.pdf |  | `d6c4a3ae3ccde220abf4fe6fc3181edda0bcd3572c7535e7954f088a51a38f01` | [Zenodo](https://zenodo.org/records/25699598/files/Jung_2026_hyperbolic-budget-clinching.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `hyperbolic-budget-clinching-1.0.0.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `check_independent_hbc.py` (-ISB, -ISBO): `SUMMARY checks=19 unexpected=0 MUT=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25699598](https://doi.org/10.5281/zenodo.25699598) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25675301](https://doi.org/10.5281/zenodo.25675301) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25661778](https://doi.org/10.5281/zenodo.25661778) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621264](https://doi.org/10.5281/zenodo.25621264) |

## Cite

```bibtex
@misc{jung25621263,
  author = {Jung, Henry Chan},
  title = {Finite-n and Single-Item Bounds for Hyperbolic Budget Clinching},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25699598}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

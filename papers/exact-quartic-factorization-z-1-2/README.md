# Exact Quartic Factorization and Z[1/2]-Integrality of the Galois-Invariant Half of the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25404959](https://doi.org/10.5281/zenodo.25404959) · [All versions: 10.5281/zenodo.25404958](https://doi.org/10.5281/zenodo.25404958) · [Zenodo record](https://zenodo.org/records/25404959)

**Keywords:** Luce model, mixture of Luce models, odd cycles, Laurent expansion, quartic factorization, Hensel lemma, 3-adic valuation, quadratic field, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the odd-cycle Luce-mixture trisecant curve W_*(v) = v r(1/v)^2 = ∑_k=0^∞ c_k v^1-k over Q(√(6)) from Suleymanov (2026), our preceding mod-9 and mod-81 analyses proved the linear lower bounds v₃(r_(k)^((a))) ≥ −k + 2 (k ≥ 1) and v₃(r_(k)^((a))) ≥ −k + 4 (k ≥ 3) on the rational branch of r(t) = r^(a)(t) + √(6) r^(b)(t). Here we eliminate the auxiliary square roots a = √(4r^2 - 2t) and b = √(4 - 2t) exactly and discover a far stronger, all-order phenomenon. Writing X = r², the defining equation F(r, a, b, t) = 0 cancels a trivial factor 64(t − X)(t − 1) and squares to the monic quartic Q(X, t) = X⁴ + (4t − 20)X³ + (2t² + 16t + 4)X² − 4t²(t + 1)X + t⁴ = 0. Over Z[(1)/(2)][[t]], an explicit four-line triangular Hensel recursion uniquely factors Q(X, t) = Q₀(X, t) Q₁(X, t) with Q₀(X, 0) = X² and Q₁(X, t) = X² − P(t)X + R(t), P(0) = 20, R(0) = 4, dividing solely by 4 = 2² at every step. Consequently, the entire Galois-invariant half of the tower lies unconditionally in Z[(1)/(2)][[t]]: P(t), R(t), (t) = -r(t)r(t), r^(a)(t), c^(a)(t) = (1)/(2)P(t), S(t) = 6 r^(b)(t)^2 ∈ Z[(1)/(2)][[t]].In particular, v_(p)(r_(k)^((a))), v_(p)(c_(k)^((a))), v_(p)(ρ_(k)), v_(p)(S_(k)) ≥ 0 for every odd prime p ≥ 3 and every order k ≥ 0—strictly superseding our earlier linear 3-adic bounds on r_(k)^((a)) for all k ≥ 5—andr_k^{(b)} ∈ Z[{1}{6}]with3^k r_k^{(b)} ∈ Z[{1}{2}] follows in one line. A standalone read-only verifier certifies 461/461 exact rational checks across four identical clean-room runs (SHA-256 85efd28d…7398).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-quartic-factorization-z-1-2.pdf |  | `f0fa898122d3aedc1ccb580d06e286f1ed2d36ba661c2166269f47cb82af1d48` | [Zenodo](https://zenodo.org/records/25404959/files/Jung_2026_exact-quartic-factorization-z-1-2.pdf?download=1) |
| exact-quartic-factorization-z-1-2-reproduction-1.0.0.zip |  | `454575ee2721e9d036de153eca6596d6a1911bba0a5eab7a4836b98f15a98046` | [Zenodo](https://zenodo.org/records/25404959/files/exact-quartic-factorization-z-1-2-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_hensel_half.py` (-ISB, -ISBO): `v2_S_0..11: [1, 0, -1, -2, -3, -4, -4, -5, -7, -8, -8, -9]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404959](https://doi.org/10.5281/zenodo.25404959) |

## Cite

```bibtex
@misc{jung25404958,
  author = {Jung, Henry Chan},
  title = {Exact Quartic Factorization and Z[1/2]-Integrality of the Galois-Invariant Half of the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25404959}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Single-Exponential Exact Rational QP for Prescribed-Revenue Bertrand Networks and Twin Uniqueness

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25820396](https://doi.org/10.5281/zenodo.25820396) · [All versions: 10.5281/zenodo.25820395](https://doi.org/10.5281/zenodo.25820395) · [Zenodo record](https://zenodo.org/records/25820396)

**Keywords:** Bertrand networks, separable concave quadratic programming, exact rational equilibrium, twin Bertrand network, isolate-free subsets, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on MohammadTaghi Hajiaghayi and Suho Shin (arXiv:2611.22216v1), we establish three exact results for Bertrand networks. First, strictly for prescribed rational revenue vectors u ∈ ℚ_(> 0)^(n), we collapse the doubly exponential 2^(2^(O(n)))poly (ℒ) real-algebraic decision and equilibrium algorithm to single-exponential poly (n ⋅ I(G), ℒ) = 2^(O(n))poly (ℒ) exact rational separable concave QP, where I(G) ≤ 2^(n) − n counts isolate-free vertex subsets (). This upgrades the output field from real-algebraic to exact rational numbers while keeping the unconstrained problem open. Second, for every unconstrained equilibrium of a signature-(1, r − 1) Twin Bertrand Network, we prove twin symmetry, atomlessness, strict slope-containment, quadratic LCP velocity uniqueness, and collapse onto the uncapped forward ODE, alongside self-dual cross-equilibrium identities for all atomless Bertrand networks (). Third, we establish complete global unconstrained uniqueness across four exhaustive regimes for all r = 2 signature-(1, 1) Twin Networks (c_12>c_11c_22), universal O(1/ρ) revenue pinning, and exact block collapse of the forward-ODE Jacobian C ⋅ DΨ with exact rational local uniqueness on the k = 1 doubling network f₁ (). No stronger prescribed-revenue single-exponential rational collapse or global r = 2 Twin uniqueness was found in a limited search.

Open question. Continuing Hajiaghayi and Shin [cited in the paper]: (1) Does the dropped-out Jacobian determinant ((CW(T))_S_last,S_last) remain strictly positive for every generic signature-(1, r − 1) Twin Network with r ≥ 3, establishing global unconstrained uniqueness? (2) Can Theorem (in the paper)’s single-exponential exact rational runtime for prescribed u be extended to unconstrained equilibrium computation? (3) On generic sparse graphs, does every equilibrium have finitely many support boundaries …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| single-exponential-exact-rational-qp-prescribed-reproduction-1.0.0.zip |  | `52b0808a0aa540ad1976bf6c9fc5a5929b6c5cb2fd7d7cf45bce750b90fa18eb` | [Zenodo](https://zenodo.org/records/25820396/files/single-exponential-exact-rational-qp-prescribed-reproduction-1.0.0.zip?download=1) |
| Jung_2026_single-exponential-exact-rational-qp-prescribed.pdf |  | `fb607cf48d957c3a6af29724d8e08978c27246f1c48459db07fad725a3df2a26` | [Zenodo](https://zenodo.org/records/25820396/files/Jung_2026_single-exponential-exact-rational-qp-prescribed.pdf?download=1) |

## Machine check before release

- `verify_bertrand_qp_twin.py` (-ISB, -ISBO): `VERDICT=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820396](https://doi.org/10.5281/zenodo.25820396) |

## Cite

```bibtex
@misc{jung25820395,
  author = {Jung, Henry Chan},
  title = {Single-Exponential Exact Rational QP for Prescribed-Revenue Bertrand Networks and Twin Uniqueness},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820396}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

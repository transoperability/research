# Dimension-Collapsed Tangent Lifting and Sharpened Bounds for Wicket-Free Linear Hypergraphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-02 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25870018](https://doi.org/10.5281/zenodo.25870018) · [All versions: 10.5281/zenodo.25870017](https://doi.org/10.5281/zenodo.25870017) · [Zenodo record](https://zenodo.org/records/25870018)

**Keywords:** linear hypergraphs, wickets, finite geometry, tangent lifting, caps, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on the tangent-lifting framework of Móricz and Nagy (arXiv:2612.50041v1), we analyze the projective lifting count and parameter constants for r-uniform linear hypergraphs without triangles and wickets. For every odd prime q ≥ 7 and d = 6, replacing the generic q¹⁴ lift denominator factor by the dimension-collapsed exterior-slope count m(6, q) = 15q²(q + 1) reduces D_(old) = 6 + 6q¹⁴ to D_(lift) = 6 + 6m(6, q) (at q = 7, 5,880 versus 678,223,072,849). For r ≥ 5, a three-edge cycle enumeration reduces the threshold in the probabilistic existence step (the existence statement of Lemma 3.3 of arXiv:2612.50041v1) from 128r⁵ to Q_0(r) = ⌈ (648)/(3125) r^3(6r^2+30r+25) ⌉ ≤ 3r^5, giving a Bertrand prime window [Q₀(r), 2Q₀(r)] ⊂ [1.244r⁵, 6r⁵] and asymptotic saving ε_(r)^(new) = Ω(r⁻²⁵/ln r). No improvement is obtained for r = 3 (Corollary 1.5, 1.69). For translation-free subsets in 𝔽_(q), exhaustive deterministic search verifies q_(min)(5) = 19 (over odd primes q ≤ 17) and witnesses of sizes 4, 5, 6 over 𝔽₇, 𝔽₁₉, 𝔽₂₉, while q_(min)(6) = 29 and non-monotonicity of r_(max)(q) are recorded as external CP-SAT solver-certified results. In characteristic 2, for any primitive cube root of unity λ ∈ 𝔽_(4^(k)) satisfying λ² + λ + 1 = 0, the two forbidden constraints in Remark 2.7 collapse to one, with a verified 6-element witness in 𝔽₁₆.

Open question. Determine r_(max)(q) as a function of q, and in particular explain the drops r_(max)(23) = 4 < 5 = r_(max)(19) and r_(max)(31) = 5 < 6 = r_(max)(29).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_dimension-collapsed-tangent-lifting-wicket-free.pdf](Jung_2026_dimension-collapsed-tangent-lifting-wicket-free.pdf) | 116,361 | `660587cec8fe503ab543dd4093c2ca1166a4ccf2e5c223d79e1e9d442845b255` | [Zenodo](https://zenodo.org/records/25870018/files/Jung_2026_dimension-collapsed-tangent-lifting-wicket-free.pdf?download=1) |
| dimension-collapsed-tangent-lifting-wicket-free-reproduction-1.0.0.zip | 141,300 | `d0794b81883a74cdc8daa1d76e4feda5f3676089212b3ff4946128f5a2e4859d` | [Zenodo](https://zenodo.org/records/25870018/files/dimension-collapsed-tangent-lifting-wicket-free-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_wicket_lift.lean`: `'WicketLiftCert.thm_24_universal_lift_gain_hierarchy' does not depend on any axioms`
- `verify_wicket_lift.c` (-O0, -O3): `ALL_5_CHECKS_PASS MORICZ_NAGY_2612_50041_WICKET_LIFT`
- `verify_wicket_lift.py` (-ISB, -ISBO): `ALL_5_CHECKS_PASS MORICZ_NAGY_2612_50041_WICKET_LIFT`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-02 | [10.5281/zenodo.25870018](https://doi.org/10.5281/zenodo.25870018) |

## Cite

```bibtex
@misc{jung25870017,
  author = {Jung, Henry Chan},
  title = {Dimension-Collapsed Tangent Lifting and Sharpened Bounds for Wicket-Free Linear Hypergraphs},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25870018}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

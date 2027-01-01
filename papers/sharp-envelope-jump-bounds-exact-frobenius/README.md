# Sharp Envelope-Jump Bounds and Exact Frobenius Attainment under Non-Redundant Extensions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25428765](https://doi.org/10.5281/zenodo.25428765) · [All versions: 10.5281/zenodo.25428764](https://doi.org/10.5281/zenodo.25428764) · [Zenodo record](https://zenodo.org/records/25428765)

**Keywords:** numerical semigroup, Apery set, Frobenius number, envelope jump bound, non-redundant extension, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, coordinate-envelope jump bound

## Abstract

Earlier work on non-redundant extensions S = ⟨x, G₀, h⟩ (h ∉ S₀) of a numerical semigroup presentation S₀ = ⟨x, g₀, …, g_(m − 1)⟩ proved universal base lower-bound monotonicity and two-barrier clipping, yet discovered that the optimal coordinate-envelope weight M_(env)^(*)(S; x) can strictly increase even as the Frobenius number F(S) drops. Here we resolve the resulting open problem by establishing a sharp universal upper bound on ΔM_(env)^(*) = M_(env)^(*)(S; x) − M_(env)^(*)(S₀; x). Defining the evicted residue set Ev(h) = {r: w₁(r) < w₀(r)} and the extension multiplicity exponent a^(*) = max_(r ∈ Ev(h))min {a: (c, a) ∈ R_(S)(w₁(r))} ≥ 1, we prove the universal inequality chain ΔM_(env)^(*) ≤ a^(*)h ≤ max_(r ∈ Ev(h))w₁(r) ≤ F(S₀). We further prove a sufficient tightness criterion: whenever gap(S₀; x) = 0, no base lower bound is clipped, and lb_(S)(h) = a^(*), the bound ΔM_(env)^(*) = a^(*)h is attained with equality. We exhibit exact Frobenius attainment ΔM_(env)^(*) = F(S₀) for a^(*) = 1 (e.g., x = 9, G₀ = (4, 6), h = 11: 20 → 31, even with positive base gap 6), exact higher-multiplicity attainment ΔM_(env)^(*) = 2h = 34 for a^(*) = 2 (x = 15, G₀ = (9, 11), h = 17: 58 → 92), strict sub-bound jumps, and large negative drops. All claims are verified by a pure-integer dual-mode script across eight suites.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-envelope-jump-bounds-exact-frobenius-reproduction-1.0.0.zip |  | `f488b2033f35f3454a8f97d00fa8cb25ae9ce6b64dd382683fda841e4930dde1` | [Zenodo](https://zenodo.org/records/25428765/files/sharp-envelope-jump-bounds-exact-frobenius-reproduction-1.0.0.zip?download=1) |
| Jung_2026_sharp-envelope-jump-bounds-exact-frobenius.pdf |  | `00b4a10888244b763d81189cbeefd902e9766b4b25e6128c54e79642a671990b` | [Zenodo](https://zenodo.org/records/25428765/files/Jung_2026_sharp-envelope-jump-bounds-exact-frobenius.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq50.py` (-ISB, -ISBO): `SUMMARY passed=8 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25428765](https://doi.org/10.5281/zenodo.25428765) |

## Cite

```bibtex
@misc{jung25428764,
  author = {Jung, Henry Chan},
  title = {Sharp Envelope-Jump Bounds and Exact Frobenius Attainment under Non-Redundant Extensions},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25428765}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Exact Pure-Ray Envelope-Jump Attainment, Parity Dichotomy, and Three-Generator Clipping Rigidity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25660664](https://doi.org/10.5281/zenodo.25660664) · [All versions: 10.5281/zenodo.25429987](https://doi.org/10.5281/zenodo.25429987) · [Zenodo record](https://zenodo.org/records/25660664)

**Keywords:** numerical semigroups, Apery set, Frobenius number, pure-ray envelope, non-redundant extension, exact attainment, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S₀ = ⟨x, g₁, …, g_(t)⟩ and a non-redundant extension S = S₀ + ⟨h⟩ (h ∉ S₀), the pure-ray boundary envelope M^ray(S) = ∑_j=1^t g_j lb_S(g_j) + h lb_S(h) (distinct from the optimal coordinate envelope M_(env)^(*)(S) of companion papers) obeys the sharp universal ceiling chain ΔM^(ray) ≤ a^(*)(h) h = w₁(a^(*)(h)h mod x) ≤ w₀(a^(*)(h)h mod x) ≤ F(S₀) + x, where a^(*)(h) = lb_(S)(h). Here we construct an explicit one-parameter template attaining both a^(*)(h) = k and exact ΔM^(ray) = k h with zero base clipping, certified in exact pure-integer arithmetic by the bundled verifier for k ≤ 141 (m ≤ 70). A companion record claims an all-parameter algebraic proof for all m ≥ 1 under the former notation; that proof is not audited or imported in this version, so the all-k statement is not asserted here (Open Question 1). Across the certified parameter range, the template splits into even and odd branches with the envelope and Frobenius identities stated in Proposition. We prove unconditionally that |G₀| = 1 never attains ΔM^(ray) = a^(*)(h) h (three-generator clipping rigidity,), so |G₀| = 2 is strictly minimal across the certified range k ≤ 141 and conjectured minimal for all k ≥ 1. Finally, we exhibit a contrast family with a^(*)(h) = k yet complete base collapse and exact negative jump ΔM^(ray) = −k(k + 1)(2k − 1), proved universally for all k ≥ 2 and certified for 1 ≤ k ≤ 120. Keywords: numerical semigroups, Apéry set, Frobenius number, pure-ray envelope, non-redundant extension, exact attainment.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unbounded-exact-envelope-jump-attainment-parity-reproduction-1.0.6.zip |  | `45885b7c7529b4eaaf9c75c8975938ca7d6071203355827be9202b8c894b42d7` | [Zenodo](https://zenodo.org/records/25660664/files/unbounded-exact-envelope-jump-attainment-parity-reproduction-1.0.6.zip?download=1) |
| Jung_2026_unbounded-exact-envelope-jump-attainment-parity.pdf |  | `585fa55a76f73144afe8eb5be3f4ca7c20304b6525f30151631adc7b67b5fc23` | [Zenodo](https://zenodo.org/records/25660664/files/Jung_2026_unbounded-exact-envelope-jump-attainment-parity.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_pure_ray_envelope.py` (-ISB, -ISBO): `SUMMARY passed=9 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25660664](https://doi.org/10.5281/zenodo.25660664) |
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25628557](https://doi.org/10.5281/zenodo.25628557) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25616264](https://doi.org/10.5281/zenodo.25616264) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25603824](https://doi.org/10.5281/zenodo.25603824) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553511](https://doi.org/10.5281/zenodo.25553511) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25500561](https://doi.org/10.5281/zenodo.25500561) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25429988](https://doi.org/10.5281/zenodo.25429988) |

## Cite

```bibtex
@misc{jung25429987,
  author = {Jung, Henry Chan},
  title = {Exact Pure-Ray Envelope-Jump Attainment, Parity Dichotomy, and Three-Generator Clipping Rigidity},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25660664}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

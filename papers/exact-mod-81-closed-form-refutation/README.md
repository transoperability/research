# Exact Mod-81 Closed Form, Refutation of the Empirical Kummer-Type Valuation Law, and Breaking of Block Constancy in the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25639427](https://doi.org/10.5281/zenodo.25639427) · [All versions: 10.5281/zenodo.25405105](https://doi.org/10.5281/zenodo.25405105) · [Zenodo record](https://zenodo.org/records/25639427)

**Keywords:** Luce model, mixture of Luce models, odd cycles, Laurent expansion, 3-adic valuation, Kummer theorem, counterexample, Frobenius congruence, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Motivated by the Luce-mixture identification problem of Suleymanov (2026), our prior work constructed the odd-cycle trisecant curve W_(*)(v) = v r(1/v)² over Q(√(6)) and proved that y(σ):= r^(b)(3σ) = ∑_k=0^∞ 3^k r_k^(b)σ^k satisfies y(σ) √(1+σ/2) 27, which in turn established the empirical Kummer 3-adic valuation law v₃(r_(k)^((b))) = −k + v₃C(2⌊k/3⌋, ⌊k/3⌋) unconditionally for all k with excess ≤ 2 (covering 0 ≤ k ≤ 39) and suggested both the all-order empirical Kummer-type law and length-3 block constancy on {3m, 3m + 1, 3m + 2}. Here we use our exact Z[(1)/(2)]-integrality theorem for S(t) = 6 r^((b))(t)² to derive the exact, all-order mod 81 closed form for y(σ): y(σ)^2 1 + (σ)/(2) - 27σ^2 + 27σ^3 + 27σ^4 81, y(σ) 1 + (σ)/(2) + 27 δ(σ) 81,whereδ(σ) (σ^2 + σ^3 + σ^5)∑_{m=0}^∞ C(2m,m)σ^{3m} {3}. This single closed form refutes both the all-order empirical Kummer-type valuation law of our prior note (not Kummer’s theorem of 1852, which we use below) and length-3 block constancy via an explicit infinite family: for every m = 81q^(′) + 41 whose quotient q^(′) has all base-3 digits in {0, 1}, we have v₃C(2m, m) ≥ 4 yet v₃(y_(3m)) = 3, v₃(y_(3m + 1)) ≥ 4, v₃(y_(3m + 2)) = 3. The exact smallest counterexample is m = 41 (k = 123,124,125), where the true valuations are (3, 4, 3) rather than (4, 4, 4) (y₁₂₃, y₁₂₄, y₁₂₅ ≡ 351,567,594 (mod 729)). Conversely, across all 0 ≤ k ≤ 122 the empirical Kummer-type law holds without exception (computationally certified). Across 0 ≤ k < 1000, zero excess-3 cancellations occur; accounts for the six drops from excess ≥ 4 to 3 (k = 123,125,366,368,852,854), while a mod 3¹⁴ Hensel recursion reveals twelve further discrepancies invisible modulo 81: two drops from excess 5 to 4 at m = 203 (k = 609,611) and ten rises above the Kummer excess (k = 204,206,367,369,447,449,690,692,933,935), giving 18 failures below 1000 (8 drops and 10 rises). A standalone read-only verifier certifies 430/430 exact checks identically in both -I -B and -I -B -O modes (stdout SHA-256 2380f9d6…6562).

Open question. Does γ_(3m + r)/27 ≡ b_(m − 1) (mod 3) hold for every m = 81q^(′) + 14 with q^(′) ∈ {0, 1}₃^(*) (verified directly at m = 14, 95,257,338,743,824,986, 1067, and by the reviewer at m = 2201, 2282, 2444, 2525, 2930, 3011, 3173, 3254), proving that no excess-3 cancellation ever occurs?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-mod-81-closed-form-refutation.pdf |  | `76e377cd8ca01b9496ee3d0c7973df2b66736efd5a1ae5fb8680589d596b2265` | [Zenodo](https://zenodo.org/records/25639427/files/Jung_2026_exact-mod-81-closed-form-refutation.pdf?download=1) |
| exact-mod-81-closed-form-refutation-reproduction-1.0.5.zip |  | `c1839245394c88082542fde58cf2bd32e1f95b635f19fb1a614b7b21042865ba` | [Zenodo](https://zenodo.org/records/25639427/files/exact-mod-81-closed-form-refutation-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod81_refute.py` (-ISB, -ISBO): `M68_BLOCK_204_206_V3: [5, 4, 5]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25639427](https://doi.org/10.5281/zenodo.25639427) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25632162](https://doi.org/10.5281/zenodo.25632162) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25603547](https://doi.org/10.5281/zenodo.25603547) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553233](https://doi.org/10.5281/zenodo.25553233) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25497958](https://doi.org/10.5281/zenodo.25497958) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405106](https://doi.org/10.5281/zenodo.25405106) |

## Cite

```bibtex
@misc{jung25405105,
  author = {Jung, Henry Chan},
  title = {Exact Mod-81 Closed Form, Refutation of the Empirical Kummer-Type Valuation Law, and Breaking of Block Constancy in the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25639427}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

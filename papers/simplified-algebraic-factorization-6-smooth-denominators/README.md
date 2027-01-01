# Simplified Algebraic Factorization, 6-Smooth Denominators, and Exact 2-Adic Valuation Laws for the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25404877](https://doi.org/10.5281/zenodo.25404877) · [All versions: 10.5281/zenodo.25404876](https://doi.org/10.5281/zenodo.25404876) · [Zenodo record](https://zenodo.org/records/25404877)

**Keywords:** Luce model, mixture of Luce models, odd cycles, Laurent expansion, 6-smooth denominators, 2-adic valuation, quadratic field, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the two-component Luce-mixture model on odd cycles C_(2m + 1) studied by Suleymanov (2026), the trisecant balance equation Φ(W, v) = R(W, W)²R(v, v)/(R(v, W)R(W, v)) = 1 defines a unique curve W_*(v) = v r(1/v)^2 = ∑_k=0^∞ c_k v^1-k near v = ∞ with every coefficient r_k, c_k ∈ Q(√(6)) and r_0 = 2+√(6). Earlier computation of c₀ through c₄ revealed exclusively 6-smooth denominators (1, 6,288, 6912, 663552) despite the presence of odd denominators 1/(2j + 1) and the norm-10 radical q_0 = 4+√(6) in the transcendental series definition of Φ. Here we resolve this arithmetic phenomenon completely. First, using the identity q² + u² = 2(r² + 1), we eliminate all artanh terms and factor the balance equation into the purely algebraic odd-parity polynomial P(r, t) = 2r(a² + 2ab) − qa²b + 2t(2r − q(2a + b)) = 0, where t = v⁻¹, a = √(4r^2-2t), b = √(4-2t), and q = √(2r^2+2-2t). Isolating q and squaring eliminates q₀ altogether, yielding an integer-coefficient polynomial F(r, a, b, t) = 0 whose derivative at r₀ is 128 r_0^4 √(6), a unit in Z[(1)/(6),√(6)] of norm −2¹⁹ ⋅ 3. A five-line induction then proves that r_k, c_k ∈ Z[(1)/(6),√(6)] for all k ≥ 0: no prime p ≥ 5 ever divides any denominator in the entire Laurent tower. Second, pushing the exact Q(√(6)) recursion to N = 30 terms (0 ≤ k ≤ 29) via pure standard-library arithmetic (474/474 checks, zero floating-point operations), we discover four exact 2-adic valuation laws governed by the binary digit sum s₂(k): v₂(r_(k)^((a))) = −(4k − s₂(k) − 1), v₂(r_(k)^((b))) = −(3k − s₂(k)), v₂(c_(k)^((b))) = −(4k − s₂(k) − 2) for all 1 ≤ k ≤ 29, and v₂(c_(k)^((a))) = −v₂(k!) for all 2 ≤ k ≤ 29 (with v₂(c₁^((a))) = +1). We also verify that 3 never divides the rational component of r_(k) or c_(k) for 0 ≤ k ≤ 29, while the √(6) components satisfy −v₃ ≤ k with exactly 15 indices of extra 3-adic cancellation.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_simplified-algebraic-factorization-6-smooth-denominators.pdf](Jung_2026_simplified-algebraic-factorization-6-smooth-denominators.pdf) | 151,300 | `bb61daa013e54e841b2ecd26ea4d0a32ad0e4ba345323f741f67639f3411a15a` | [Zenodo](https://zenodo.org/records/25404877/files/Jung_2026_simplified-algebraic-factorization-6-smooth-denominators.pdf?download=1) |
| simplified-algebraic-factorization-6-smooth-denominators-reproduction-1.0.0.zip | 180,522 | `e713b8792c2a0b7e7a42fb02e72b0774f2ed13c7d0d65f0c4e01771d7f3592c6` | [Zenodo](https://zenodo.org/records/25404877/files/simplified-algebraic-factorization-6-smooth-denominators-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_laurent_denom.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404877](https://doi.org/10.5281/zenodo.25404877) |

## Cite

```bibtex
@misc{jung25404876,
  author = {Jung, Henry Chan},
  title = {Simplified Algebraic Factorization, 6-Smooth Denominators, and Exact 2-Adic Valuation Laws for the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25404877}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

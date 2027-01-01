# Minimal Double-Lift Realizations, Universal Four-Orbit Determinant Certificates in Case B, and the Complete All-Coprime Two-Block Diagonal Strict-Floor Theorem on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25466853](https://doi.org/10.5281/zenodo.25466853) · [All versions: 10.5281/zenodo.25466852](https://doi.org/10.5281/zenodo.25466852) · [Zenodo record](https://zenodo.org/records/25466853)

**Keywords:** cut cone, Lorentz metric, weight height, diagonal partitions, double-lift, four-orbit determinant, strict-floor bound, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The Unconditional Case A Two-Block Diagonal Strict-Floor Theorem proved the bound H^(*)(d, d; q₁, q₂) ≤ ⌊Q/2⌋ for every d ≥ 4 and q = (q₁, q₂) ∈ ℤ_(≥ 2)² with Q = q₁ + q₂ > 2d, gcd (Q, d) = 1, and gcd (q₂, d) = 1 (or gcd (q₁, d) = 1 by symmetry), leaving Open Question 1 of: Case B, where g₁:= gcd (q₁, d) ≥ 2 and g₂:= gcd (q₂, d) ≥ 2 simultaneously (so gcd (g₁, g₂) = 1, d has at least two distinct prime factors, and no single-lift weight v = (1, c) satisfies d ∣ (q₁ + cq₂)). Here we resolve Case B completely and unconditionally in a single five-line construction (). Writing d = g₁g₂d₀, q₁ = g₁q₁^(′), q₂ = g₂q₂^(′), the minimal double-lift weight v = (v₁, v₂):= (g₂, g₁w₂) (with unique w₂ ∈ {1, …, d₀} solving d₀ ∣ q₁^(′) + w₂q₂^(′)) satisfies v_1 + v_2 ≤ (5)/(6) d < d and S:= (v₁q₁ + v₂q₂)/d ≤ ⌊(Q − 1)/2⌋. Pairing v with the unit-anchored positive weight u = (1, S − 1) immediately yields strict height H ≤ ⌊Q/2⌋ − 1 and four explicit balanced orbits O₁ = (v₁, 0, 1, 0), O₂ = (v₂, 0, 0, 1), O₃ = (v₁ + v₂, 0, 1, 1), and O₄ = (a₁, 1, b₁, b₂) whose 4 × 4 quadratic cut-profile determinant equals 2v₁v₂(q₁ − 1)(q₂ − 1)(d − 1) > 0 identically. Combined with, this establishes the Complete All-Coprime Two-Block Diagonal Strict-Floor Theorem (Corollary): H^(*)(d, d; q₁, q₂) ≤ ⌊Q/2⌋ holds unconditionally for every d ≥ 4, Q > 2d, and gcd (Q, d) = 1. A pure-rational verifier audits 1,572 Case B four-orbit certificates (d ∈ [6, 28]) and 1,373 all-coprime partitions (d ∈ [4, 10]) with zero exceptions, plus a single-lift impossibility control at (6, 6; 3, 10).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_minimal-double-lift-realizations-universal-four.pdf |  | `7e0584891e0fbc7dcd578bf6f927494cf7b24ff6c592d579fba34ad2777eab72` | [Zenodo](https://zenodo.org/records/25466853/files/Jung_2026_minimal-double-lift-realizations-universal-four.pdf?download=1) |
| minimal-double-lift-realizations-universal-four-reproduction-1.0.0.zip |  | `a3f6a6de868bdd318323deb9494536accb9dd905cf73899c646de983ea11d48d` | [Zenodo](https://zenodo.org/records/25466853/files/minimal-double-lift-realizations-universal-four-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_casebfloor.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_casebfloor.py` (-ISB, -ISBO): `ALL_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466853](https://doi.org/10.5281/zenodo.25466853) |

## Cite

```bibtex
@misc{jung25466852,
  author = {Jung, Henry Chan},
  title = {Minimal Double-Lift Realizations, Universal Four-Orbit Determinant Certificates in Case B, and the Complete All-Coprime Two-Block Diagonal Strict-Floor Theorem on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466853}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

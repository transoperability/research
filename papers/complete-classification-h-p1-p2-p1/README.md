# Complete Classification of H*(p1, p2; p1, p1) for All 2 <= p1 < p2, Universal Modular-Collision Jumps, and the Sharp p1 = 2, 3 Threshold Above 1/2 on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25466991](https://doi.org/10.5281/zenodo.25466991) · [All versions: 10.5281/zenodo.25466990](https://doi.org/10.5281/zenodo.25466990) · [Zenodo record](https://zenodo.org/records/25466991)

**Keywords:** cut cone, Lorentz metric, weight height, non-diagonal partitions, concave-difference determinant, modular-collision jump, sharp threshold, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Resolving Open Question 2 of, we determine the exact weight height H^(*)(p₁, p₂; p₁, p₁) in closed form for every non-diagonal pair of integers 2 ≤ p₁ < p₂—both prime and composite, coprime and non-coprime—on the Lorentz cut-cone boundary. Put g:= gcd (p₁, p₂), a:= p₁/g, b:= p₂/g, and let λ(p₁, p₂):= max (a, ⌈(b + 1)/2⌉) denote the universal total-balance lower bound. We prove that H^(*)(p₁, p₂; p₁, p₁) = λ(p₁, p₂) + 1 if and only if g = 1 and either p₂ ≡ −1 (mod 2p₁) (for any p₁ ≥ 2, driven by a rank-3 zero-row collapse a₁(p₁ − a₁) = 0) or p₁ is odd and p₂ ≡ −2 (mod 2p₁) (driven by a rank-3 mod-p₁ column collision a₁(p₁ − a₁) = b₁(p₁ − b₁) together with a secondary zero-row collapse), and H^(*)(p₁, p₂; p₁, p₁) = λ(p₁, p₂) in all other cases (). Whenever g ≥ 2, the strictly interior coordinate a₁ = a ∈ [1, p₁ − 1] breaks both modular obstructions and annihilates every jump. The entire upper-bound proof reduces to a single four-orbit concave-difference determinant identity of exact magnitude 2min (r₁r₂, (p₁ − r₁)(p₁ − r₂))(p₁ − 1)²v₁(p₂ − v₁) > 0 for g = 1 and 2r₁r₂(p₁ − 1)²(gv₁)(p₂ − gv₁) > 0 for g ≥ 2 (). As a striking consequence, even though the +1 modular-collision jump persists for every p₁ ≥ 2, its lift is absorbed by the +p₁/2 denominator cushion for all p₁ ≥ 4, proving that p₁ ∈ {2, 3} are the unique positive block sizes with H^(*)(p₁, p₂; p₁, p₁)/(p₁ + p₂) > 1/2, while sup_(p₂ > p₁, gcd (p₁, p₂) = 1)H^(*)(p₁, p₂; p₁, p₁)/(p₁ + p₂) = 3/5, 4/7, 1/2 for p₁ = 2, 3 and all p₁ ≥ 4, respectively (). All theorems and rank-3 obstructions are independently certified in exact rational arithmetic (891 checks, zero floats, zero failures).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| complete-classification-h-p1-p2-p1-reproduction-1.0.0.zip |  | `d666182b708efe77f93dc0f55917d210de19b59c553dd3e1266308bffb307d5e` | [Zenodo](https://zenodo.org/records/25466991/files/complete-classification-h-p1-p2-p1-reproduction-1.0.0.zip?download=1) |
| Jung_2026_complete-classification-h-p1-p2-p1.pdf |  | `6de3fbf03b61b03dcbf4676471519648d12a3ff9f0311a5ae0195e96495af4ab` | [Zenodo](https://zenodo.org/records/25466991/files/Jung_2026_complete-classification-h-p1-p2-p1.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_generalp1jump.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_generalp1jump.py` (-ISB, -ISBO): `ALL_AUDITS_PASS: checked=891, failures=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466991](https://doi.org/10.5281/zenodo.25466991) |

## Cite

```bibtex
@misc{jung25466990,
  author = {Jung, Henry Chan},
  title = {Complete Classification of H*(p1, p2; p1, p1) for All 2 <= p1 < p2, Universal Modular-Collision Jumps, and the Sharp p1 = 2, 3 Threshold Above 1/2 on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466991}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Exact Minimum Base Orders n_min(4)=12, n_min(5)=11, and n_min(c)=9 for 10<=c<=19, with the Omega(sqrt(c)) Pair-Packing Divergence Law

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25445370](https://doi.org/10.5281/zenodo.25445370) · [All versions: 10.5281/zenodo.25445369](https://doi.org/10.5281/zenodo.25445369) · [Zenodo record](https://zenodo.org/records/25445370)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, $C_4$-free graphs, uniform blow-ups, defect ratio unimodality, pair-packing bound

## Abstract

We determine exact minimum base orders n_(min)(c) for connected C₄-free graphs G = (V, E) whose uniform blow-up weight assignment k ∈ {1, c}^(V) (c ≥ 3) produces a globally strictly U-shaped defect ratio R(a) on ℤ_(≥ 2) with unique minimum at â = 3. Using the exact identity 3W(d,3)-(c+4)W(d,2) = (1)/(2)d(d-1)(d-c) together with the C₄-free pair-packing constraint ∑_(u ∈ A_(low))C(d_(u), 2) ≤ C(|B|,2), we prove three main results. First, n_(min)(c) obeys the unconditional lower bound n_min(c) > (7)/(2) + c + (13)/(4) for all c ≥ 3, establishing lim_(c → ∞)n_(min)(c) = +∞ at rate (√(c)). Second, the global floor over all c ≥ 3 is exactly min_(c ≥ 3)n_(min)(c) = 9; no c ≤ 9 achieves n = 9, and every integer c in the exact quadratic window 10 ≤ c ≤ 19 attains n_(min)(c) = 9 via the 9-vertex tree T₉^((c)), certified by strictly positive shifted forward-difference polynomials Δ(u + 3) of degrees 2c − 2. Third, we resolve the tightness of the earlier upper bounds for c = 4 and c = 5 by proving n_(min)(4) = 12 and n_(min)(5) = 11 exactly; in both cases, the unique pair-packing survivor at order n_(min)(c) − 1 contains three vertices of degree 3 inside a 5-element set B, contradicting inclusion–exclusion (|S₁ ∪ S₂ ∪ S₃| ≥ 6 > 5).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-minimum-base-orders-n-min-reproduction-1.0.0.zip |  | `03f3ecd8a06ce98bd45c15d8cd79dd81f13286ae042094b4885a59c4a4645132` | [Zenodo](https://zenodo.org/records/25445370/files/exact-minimum-base-orders-n-min-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-minimum-base-orders-n-min.pdf |  | `6436a6df02661923f682ca1c5a0285e11bfa471b8961f1a6bff220beea69c67c` | [Zenodo](https://zenodo.org/records/25445370/files/Jung_2026_exact-minimum-base-orders-n-min.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h113.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h113.py` (-ISB, -ISBO): `N_MIN_FLOOR=9 N_MIN_C4=12 N_MIN_C5=11 C6_TO_C9_GE=10 N_MIN_WINDOW=10..19_EQ_9 TIE_LOW=9 TIE_HIGH=20 T9_10_R3=107/28 T9_1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25445370](https://doi.org/10.5281/zenodo.25445370) |

## Cite

```bibtex
@misc{jung25445369,
  author = {Jung, Henry Chan},
  title = {Exact Minimum Base Orders n_min(4)=12, n_min(5)=11, and n_min(c)=9 for 10<=c<=19, with the Omega(sqrt(c)) Pair-Packing Divergence Law},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25445370}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

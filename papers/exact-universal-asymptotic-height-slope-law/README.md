# The Exact Universal Asymptotic Height-Slope Law gcd(p)/P, the 1/3-to-1/2 Dichotomy, and Zero-Exception Half-Sum Bounds for Diagonal Partitions on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25466953](https://doi.org/10.5281/zenodo.25466953) · [All versions: 10.5281/zenodo.25466952](https://doi.org/10.5281/zenodo.25466952) · [Zenodo record](https://zenodo.org/records/25466953)

**Keywords:** cut cone, Lorentz metric, weight height, asymptotic slope, primitive sum, Frobenius number, diagonal partitions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a fixed multi-positive block tuple p = (p₁, …, p_(r)) ∈ ℤ_(≥ 2)^(r) (r ≥ 2) with sum P:= ∑_i=1^r p_i, divisor g:= gcd (p₁, …, p_(r)), and primitive sum P̃:= P/g on the Lorentz cut-cone boundary, recent work established the exact asymptotic height-to-sum slope 1/P when g ∣ Q and 1/r on uniform-divisor tuples p = d^(r), leaving Open Questions 1 and 2 of: what is limsup_(Q → ∞)H^(*)(p; q)/Q for an arbitrary tuple p, and does H^(*)(d, d; q) ≤ ⌊Q/2⌋ hold without exception for all d ≥ 4? We resolve Open Question 1 in full generality and establish the sharp diagonal half-sum mechanism behind Open Question 2. First, we prove the Universal g^(′)-Scaled Full-Rank Theorem (), showing that uniform negative weights v = g^(′)1_(s) (g^(′):= g/gcd (Q, g)) yield full-rank realizations across all three primitive regimes (p̃_(min) ≥ 2, p̃_(min) = 1 < p̃_(max), and p = g^(r) via a closed-form 4g^(′) determinant identity). Second, combining with the Frobenius coin theorem and a two-line modular lower bound proves the Exact Universal Asymptotic Height-Slope Law (): limsup_(Q → ∞)max_(s ≥ 2, ∑q_(j) = Q)H^(*)(p; q)/Q = gcd (p₁, …, p_(r))/P = 1/P̃ for every r ≥ 2 and every p ∈ ℤ_(≥ 2)^(r). This immediately implies a sharp 1/3-to-1/2 dichotomy (Corollary): the asymptotic slope lies strictly in (0, (1)/(3)] for every non-diagonal tuple p (r ≥ 3 or p₁ ≠ p₂), and reaches (1)/(2) if and only if p = (d, d). Third, for diagonal partitions p = (d, d) with d ≥ 4, we prove that the coprime-tail family q = (d, q₂) and every d ∣ Q or gcd (Q, d) ≥ 2 partition satisfy the zero-exception strict-floor bound H^(*)(d, d; q) ≤ ⌊Q/2⌋ via a built-in (d − 1)-unit weight cushion (). A pure-rational standard-library verifier independently audits 806 exact full-rank certificates (including all 402 partitions with d ∈ {4, 5, 6}, s ∈ {2, 3, 4}, 2d < Q ≤ 16 with zero exceptions) and 97 exact 4g^(′) determinant identities, plus a Case-2 non-coprime falsification control.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-universal-asymptotic-height-slope-law.pdf |  | `4eb852b4f933c8285305e54f152b8e44f89f6bb30cab8e642e9a973d61d74e68` | [Zenodo](https://zenodo.org/records/25466953/files/Jung_2026_exact-universal-asymptotic-height-slope-law.pdf?download=1) |
| exact-universal-asymptotic-height-slope-law-reproduction-1.0.0.zip |  | `2727b4e22ff412cb919f37e7db9cf38040ccda282480273d3a6faa0f4f54d066` | [Zenodo](https://zenodo.org/records/25466953/files/exact-universal-asymptotic-height-slope-law-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_exact_slope.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_exact_slope.py` (-ISB, -ISBO): `ALL_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466953](https://doi.org/10.5281/zenodo.25466953) |

## Cite

```bibtex
@misc{jung25466952,
  author = {Jung, Henry Chan},
  title = {The Exact Universal Asymptotic Height-Slope Law gcd(p)/P, the 1/3-to-1/2 Dichotomy, and Zero-Exception Half-Sum Bounds for Diagonal Partitions on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466953}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

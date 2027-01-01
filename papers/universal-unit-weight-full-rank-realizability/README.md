# Universal Unit-Weight Full-Rank Realizability, Exact 1/P and 1/r Asymptotic Height Laws, and Complete Sharp Half-Sum Characterization for p=(3,3) on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25467576](https://doi.org/10.5281/zenodo.25467576) · [All versions: 10.5281/zenodo.25467575](https://doi.org/10.5281/zenodo.25467575) · [Zenodo record](https://zenodo.org/records/25467576)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, universal unit-weight full-rank realizability, exact 1/p, 1/r asymptotic height laws

## Abstract

For a multi-positive (r, s)-block partition (p; q) ∈ ℤ_(≥ 2)^(r + s) (r, s ≥ 2) with unequal sums P:= ∑_i=1^r p_i < Q:= ∑_j=1^s q_j on the Lorentz cut-cone boundary, recent work established the universal linear weight-height bound H^(*)(p; q) ≤ Q − 2 and pinned the universal height-to-sum constant inside c^* ∈ [(3)/(5), 1] together with a complete sharp half-sum theorem for p = (2, 2). We resolve the asymptotic behavior of H^(*)(p; q)/Q across arbitrary signatures (r, s) and establish the next complete sharp half-sum slice p = (3, 3). First, we prove the Universal Unit-Negative-Weight Full-Rank Theorem (): whenever ∑_i=1^r p_i u_i = Q admits any positive integer solution u ∈ ℤ_(≥ 1)^(r), the unit-weight pair (u; 1_(s)) is automatically full-rank with H^(*)(p; q) ≤ max_(i)u_(i) ≤ ⌊(Q − 2)/2⌋. Combining this with the Frobenius coin theorem yields the exact asymptotic slope lim_(Q → ∞, g ∣ Q)H^(*)(p; q)/Q = 1/P (g:= gcd (p₁, …, p_(r))) uniformly over all s ≥ 2 and q ∈ ℤ_(≥ 2)^(s). Second, we prove a closed-form Modular Quadratic Superadditivity Lemma () and use it to establish the exact 1/r asymptotic height law on uniform-divisor partitions p = d^(r), q = (d^(s − 1), q_(s)) with gcd (d, q_(s)) = 1 (), revealing an exact factor-of-d arithmetic phase transition between d ∣ Q (slope 1/(rd)) and gcd (d, q_(s)) = 1 (slope 1/r), as well as a general-d quadratic-profile collision obstruction. Third, we prove the complete sharp half-sum theorem for p = (3, 3) across every s ≥ 2 and Q ≥ 7 (): H^(*)(3, 3; q) ≤ ⌈Q/6⌉ when 3 ∣ Q, and H^(*)(3, 3; q) ≤ ⌊Q/2⌋ when 3 ∤ Q except uniquely on the mod-3 collision family q = (3, 6m + 4) where H^(*) = (Q + 1)/2. A pure-rational standard-library verifier independently audits 1,115 exact full-rank certificates and 1,015 modular superadditivity identities, together with a mod-5 quadratic-profile collision falsification control.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-unit-weight-full-rank-realizability.pdf |  | `8d83fa8c76272d463c17edeaee1497036c5c5051d6d60519b95526645454b325` | [Zenodo](https://zenodo.org/records/25467576/files/Jung_2026_universal-unit-weight-full-rank-realizability.pdf?download=1) |
| universal-unit-weight-full-rank-realizability-reproduction-1.0.0.zip |  | `b1f3c17c81cb540c55f2e271afed43e37691d92bed9421b940dd71411916e501` | [Zenodo](https://zenodo.org/records/25467576/files/universal-unit-weight-full-rank-realizability-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_unit_weight.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_unit_weight.py` (-ISB, -ISBO): `ALL_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467576](https://doi.org/10.5281/zenodo.25467576) |

## Cite

```bibtex
@misc{jung25467575,
  author = {Jung, Henry Chan},
  title = {Universal Unit-Weight Full-Rank Realizability, Exact 1/P and 1/r Asymptotic Height Laws, and Complete Sharp Half-Sum Characterization for p=(3,3) on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467576}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

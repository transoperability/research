# The Complete Pseudo-Frobenius Spectrum and Multi-Period Invariance of the Master Gorenstein Wave

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25850682](https://doi.org/10.5281/zenodo.25850682) · [All versions: 10.5281/zenodo.25469174](https://doi.org/10.5281/zenodo.25469174) · [Zenodo record](https://zenodo.org/records/25850682)

**Keywords:** numerical semigroup, pseudo-Frobenius set, canonical ideal, residue, Gorenstein periodicity, Cohen-Macaulay type, B2AGI, Transoperability, Theory of Transoperability, ToT, Cohen--Macaulay type

## Abstract

We certify, across fourteen configurations spanning two to six full periods (683 distinct semigroups), two global structural laws for the odd-w almost-interval numerical semigroup family S_(w, 2)(p_(j), d) = ⟨x_(j) − d, x_(j) − w, …, x_(j) + w⟩ (d = 2 − w + 2wm, T = d + w, x_(j) = p_(j)d + 2) along the strictly linear right echo ladder p_(j) = p₀ + j, j_(R)(k) = 2(k + 1)m, k = k^(*) + s (k^(*) = (w − 1)/2, s ≥ 0), and state them as conjectures for all parameters (the periodicity of the type itself follows from O’Neill and Pelayo’s theorem on shifted monoids, arXiv:1708.09527): first, exact multi-period invariance with zero secular drift across consecutive periods of length P = mw + 1, where the canonical trace residue colen_(R)(s) = res(S), minimal generator count μ_(R)(s), Cohen–Macaulay type t_(R)(s), and Frobenius remainder F_(j_(R)) mod e_(j_(R)) repeat identically while the multiplicity advances by the exact algebraic step Δe = mdT = 2md(mw + 1). Second, the complete closed-form shifted pseudo-Frobenius spectrum PF₀(S) = {F(S) − q: q ∈ PF(S)} (equivalently, the canonical ideal generators K(S)) at every tested position s: for s ≡ 0 (mod P) we have PF₀(S) = {0} (Gorenstein), while for s ≡ bw + u + 1 (mod P) (0 ≤ b ≤ m − 1, 0 ≤ u ≤ w − 1) we have PF₀(S) = {0} ∪ {(m − 1 − b)e + (m − b)(d − w) + h: 0 ≤ h ≤ 2u}. This yields a sharp duality contrast under palindrome reflection s ↦ P − s: while colen_(R) and μ_(R) are palindromic on the verified range (and conjecturally in general), the non-Gorenstein type t_(R)(s) = 2u + 2 (with t_(R) = 1 at s_(r) = 0) forms a period-w sawtooth obeying the complementary involution t_(R)(s) + t_(R)(P − s) = 2w + 2, and the cluster quotient and base remainder satisfy q(s) + q(P − s) = m − 1 and r₀(s) + r₀(P − s) = (m + 1)(d − w). All results are certified by a standalone pure-integer verifier across 2,035 checks in 4 gates (Gate 3 is implied by Gate 2; see Section 4).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| complete-pseudo-frobenius-spectrum-multi-period-reproduction-1.0.2.zip | 166,391 | `e2fecc4cefc807efb8baedc638a658c85f3c5363db9c35ec0421b1ad0242c21a` | [Zenodo](https://zenodo.org/records/25850682/files/complete-pseudo-frobenius-spectrum-multi-period-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_complete-pseudo-frobenius-spectrum-multi-period.pdf](Jung_2026_complete-pseudo-frobenius-spectrum-multi-period.pdf) | 153,928 | `850405e1c4266f891918ead184f535d54f57f398461b5fe10bf69ecde213bb65` | [Zenodo](https://zenodo.org/records/25850682/files/Jung_2026_complete-pseudo-frobenius-spectrum-multi-period.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq86.py` (-ISB, -ISBO): `RESULT: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25850682](https://doi.org/10.5281/zenodo.25850682) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25834601](https://doi.org/10.5281/zenodo.25834601) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469175](https://doi.org/10.5281/zenodo.25469175) |

## Cite

```bibtex
@misc{jung25469174,
  author = {Jung, Henry Chan},
  title = {The Complete Pseudo-Frobenius Spectrum and Multi-Period Invariance of the Master Gorenstein Wave},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25850682}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

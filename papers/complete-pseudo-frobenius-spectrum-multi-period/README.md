# The Complete Pseudo-Frobenius Spectrum and Multi-Period Invariance of the Master Gorenstein Wave

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25469175](https://doi.org/10.5281/zenodo.25469175) · [All versions: 10.5281/zenodo.25469174](https://doi.org/10.5281/zenodo.25469174) · [Zenodo record](https://zenodo.org/records/25469175)

**Keywords:** numerical semigroup, pseudo-Frobenius set, canonical ideal, Gorenstein periodicity, Cohen-Macaulay type, B2AGI, Transoperability, Theory of Transoperability, ToT, Cohen--Macaulay type

## Abstract

We resolve two global structural questions for the odd-w almost-interval numerical semigroup family S_(w, 2)(p_(j), d) = ⟨x_(j) − d, x_(j) − w, …, x_(j) + w⟩ (d = 2 − w + 2wm, T = d + w, x_(j) = p_(j)d + 2) along the strictly linear right echo ladder p_(j) = p₀ + j, j_(R)(k) = 2(k + 1)m, k = k^(*) + s (k^(*) = (w − 1)/2, s ≥ 0). First, we establish exact multi-period invariance with zero secular drift: across consecutive periods of length P = mw + 1, the invariants colen_(R)(s), μ_(R)(s), Cohen–Macaulay type t_(R)(s), and Frobenius remainder F_(j_(R)) mod e_(j_(R)) repeat identically while the multiplicity advances by the exact constant Δe = mdT = 2md(mw + 1). Second, we determine the complete closed-form shifted pseudo-Frobenius spectrum PF₀(S) = {F(S) − q: q ∈ PF(S)} (equivalently, the canonical ideal generators K(S)) at every position s ≥ 0: for s ≡ 0 (mod P) we have PF₀(S) = {0} (Gorenstein), while for s ≡ bw + u + 1 (mod P) (0 ≤ b ≤ m − 1, 0 ≤ u ≤ w − 1) we have PF₀(S) = {0} ∪ {(m − 1 − b)e + (m − b)(d − w) + h: 0 ≤ h ≤ 2u}. This yields a sharp duality contrast under palindrome reflection s ↦ P − s: while colen_(R) and μ_(R) are palindromic, the type t_(R)(s) = 2u + 2 forms a period-w sawtooth obeying the complementary involution t_(R)(s) + t_(R)(P − s) = 2w + 2, and the cluster quotient and base remainder satisfy q(s) + q(P − s) = m − 1 and r₀(s) + r₀(P − s) = (m + 1)(d − w). All results are certified by a standalone pure-integer verifier across 889 checks in 4 gates.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| complete-pseudo-frobenius-spectrum-multi-period-reproduction-1.0.0.zip | 148,131 | `923564685199cdda0905f934ec3c8aba41b8739eb91b715b46e76ed45f6bdd65` | [Zenodo](https://zenodo.org/records/25469175/files/complete-pseudo-frobenius-spectrum-multi-period-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_complete-pseudo-frobenius-spectrum-multi-period.pdf](Jung_2026_complete-pseudo-frobenius-spectrum-multi-period.pdf) | 142,077 | `bd8dc89cbf046ef475b76468c0aea0281346574722623dae39223e21875033b6` | [Zenodo](https://zenodo.org/records/25469175/files/Jung_2026_complete-pseudo-frobenius-spectrum-multi-period.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq86.py` (-ISB, -ISBO): `RESULT: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469175](https://doi.org/10.5281/zenodo.25469175) |

## Cite

```bibtex
@misc{jung25469174,
  author = {Jung, Henry Chan},
  title = {The Complete Pseudo-Frobenius Spectrum and Multi-Period Invariance of the Master Gorenstein Wave},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25469175}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

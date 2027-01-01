# Standing-wave and parity laws for shifted interval numerical semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25838781](https://doi.org/10.5281/zenodo.25838781) · [All versions: 10.5281/zenodo.25468300](https://doi.org/10.5281/zenodo.25468300) · [Zenodo record](https://zenodo.org/records/25838781)

**Keywords:** numerical semigroups, canonical trace ideal, residue, Cohen-Macaulay type, standing wave, apex parity, B2AGI, Transoperability, Theory of Transoperability, ToT, Cohen--Macaulay type

## Abstract

Along the bounded branches d = 2 − w + 2wm (m ≥ 1) of the numerical semigroup family S_(w, 2)(p, d) = ⟨x − d, x − w, …, x + w⟩ with x = pd + 2 and even period T = d + w = 2(wm + 1), prior work at w = 3 and w = 2 found a saturated standing wave of ceiling 6w, alternating colength steps, and a (5, 7) apex parity switch. Here we test whether those single-width laws lift to general width w, at w = 5 (odd) and w = 4, 6 (even), with extended checks at w = 7 and w = 8; the resulting formulas in w are certified on the finite ranges stated below and conjectured for all w. For odd w ∈ {3, 5, 7}, the (2m − 1)-point centered window obeys one unified law (with the full 6w-ceiling and 3w-crater standing wave appearing for windows with m ≥ 4): generator counts cap at μ = 6w with craters 3w and edge caps (2w + 2, 4w + 2); Cohen–Macaulay type t(S) = |PF (S)| strictly alternates (w + 1, 2w + 1); colengths (the residue res (S) of Herzog–Hibi–Stamate) start at (w + 1)m − w and climb by alternating steps (wm + w + 1, wm − 3w + 1) separated by exactly 4w; and the midpoint colength equals wm² − (w − 2)m + (2w − 1) (even m) or wm² − (w − 2)m − 1 (odd m). For even w ∈ {2, 4, 6, 8}, testing w = 4 corrects our earlier w = 2 extrapolation (2w + 3, 2w): at the apex k = m (m ≥ 2), colen (m) = m(wm − w + 1) and the conjectured parity law is (μ, t) = (2w + 1, 2) for even m and (3w + 1, w + 2) for odd m. We also document symmetry breaking at (w, m) = (4, 4), where colen and μ remain palindromic across the half-period while t(S) switches from (6, 2) on the rising ramp to (8, 4) on the falling ramp.

Open question. Analytical proof of Conjecture (in the paper) (odd w). Prove Propositions (in the paper) and (in the paper) directly for every odd w ≥ 3 and every m ≥ 1 by exhibiting the exact Apéry set Ap (S_(w, 2); x − d) and pseudo-Frobenius set PF (S_(w, 2)) across the centered window.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-odd-w-standing-wave-laws-reproduction-1.0.2.zip |  | `3f064b3df5df2613dabba1a2ca9f6b8153f9de4876c743aedab2155968483aaf` | [Zenodo](https://zenodo.org/records/25838781/files/universal-odd-w-standing-wave-laws-reproduction-1.0.2.zip?download=1) |
| Jung_2026_universal-odd-w-standing-wave-laws.pdf |  | `1e8430316cf2b3c8806bce615570bd0a7da3968dabecf02da3094f60312dcfbc` | [Zenodo](https://zenodo.org/records/25838781/files/Jung_2026_universal-odd-w-standing-wave-laws.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq74.py` (-ISB, -ISBO): `TOTAL: 8/8 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25838781](https://doi.org/10.5281/zenodo.25838781) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25837135](https://doi.org/10.5281/zenodo.25837135) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468301](https://doi.org/10.5281/zenodo.25468301) |

## Cite

```bibtex
@misc{jung25468300,
  author = {Jung, Henry Chan},
  title = {Standing-wave and parity laws for shifted interval numerical semigroups},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25838781}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

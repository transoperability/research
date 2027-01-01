# A w-Independent Gorenstein Zero Residue 1-2m and the m=3 Twin-Peak Midpoint Crater on the Bounded Branches of ⟨ x-d, x-w, …, x+w ⟩

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25847997](https://doi.org/10.5281/zenodo.25847997) · [All versions: 10.5281/zenodo.25468126](https://doi.org/10.5281/zenodo.25468126) · [Zenodo record](https://zenodo.org/records/25847997)

**Keywords:** numerical semigroups, canonical trace ideal, Gorenstein zero, midpoint crater, colength, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\quad \textbfMSC 2020: 20M25, 13H10

## Abstract

On the bounded branches d = 2 − w + 2wm (m ≥ 1) of the numerical semigroup family S_(w, 2)(p, d) = ⟨x − d, x − w, …, x + w⟩ with x = pd + 2 and even period T = d + w = 2(wm + 1), earlier records of this series gave distinct parity-dependent expressions for the Gorenstein zero residues modulo T. Here we show by a two-line integer identity valid for all integers w, m that the odd-w formula equals r₀ = T + 1 − 2m directly while the even-w formula equals the antipode r₀ + T/2: both parities share the w-independent anchor r₀ ≡ 1 − 2m (mod T). For p = 2T + r (0 ≤ r < T), the residue r₀ ≡ 1 − 2m (mod T) is a Gorenstein zero (colen (tr (S)) = 0, μ(tr (S)) = 1) at every tested pair (w, m) across the full grid w ∈ {2, …, 7}, m ∈ {1, 2, 3} (18 pairs: 13 core pairs and 5 extended pairs in Gate 10), and at every tested even-w pair the antipode r₀ + T/2 (mod T) is a second zero. The general statement for all w ≥ 2 and m ≥ 1 remains conjectured (Open Question 1). Next, in the shifted coordinate k ≡ r − r₀ (mod T), we determine the exact m = 3 profile for w ∈ {3, …, 7}: the first six values follow the linear stencils colen (0…5) = [0, 2w + 1, 4w + 2, 6w + 3, 4w + 7, 2w + 5] and μ(0…5) = [1, 2w + 2, 2w + 1, 3w + 1, 4w − 1, 2w + 2] (sharp at w ≥ 3; fails at w = 2, k = 5). Finally, at the odd-w midpoint k = T/2 = 3w + 1 (w ∈ {3, 5, 7}), the single m = 2 spike splits into a twin-peak crater: μ(T/2) = 3w flanked by μ(T/2 ± 1) = 4w + 2 with colen (T/2) = 6w + 5 and colen (T/2 ± 1) = 6w + 4. All finite claims are checked by a pure-integer Python script (Python 3.9+ compatible, zero floating-point operations, 10/10 gates, 52 checked items) with a failing negative control.

Open question. Analytical proof of the 1 − 2m Gorenstein zero. Prove directly from the Apéry set Ap (S_(w, 2), x − d) that S_(w, 2)(2T + 1 − 2m, 2 − w + 2wm) is symmetric for every w ≥ 2 and every m ≥ 1 (and for even w at r₀ + T/2). Currently checked for all 18 pairs with w ∈ {2, …, 7}, m ∈ {1, 2, 3} (and reported independently for w ≤ 12, m ≤ 6 in post-release review; not bundled in the verifier).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-1-2m-gorenstein-zero-law-reproduction-1.0.1.zip | 139,076 | `328eeb6d07a31691e934e8f505dcd1049d8080fa1b3b7525e32b63cd5d84e7e0` | [Zenodo](https://zenodo.org/records/25847997/files/universal-1-2m-gorenstein-zero-law-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_universal-1-2m-gorenstein-zero-law.pdf](Jung_2026_universal-1-2m-gorenstein-zero-law.pdf) | 125,771 | `75ef77d7b44171f9ad9f9644ceb7fb678dbdb5bfa01a2a9f95f92efd68382280` | [Zenodo](https://zenodo.org/records/25847997/files/Jung_2026_universal-1-2m-gorenstein-zero-law.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq70.py` (-ISB, -ISBO): `SUMMARY: 10/10 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25847997](https://doi.org/10.5281/zenodo.25847997) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468127](https://doi.org/10.5281/zenodo.25468127) |

## Cite

```bibtex
@misc{jung25468126,
  author = {Jung, Henry Chan},
  title = {A w-Independent Gorenstein Zero Residue 1-2m and the m=3 Twin-Peak Midpoint Crater on the Bounded Branches of ⟨ x-d, x-w, …, x+w ⟩},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25847997}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

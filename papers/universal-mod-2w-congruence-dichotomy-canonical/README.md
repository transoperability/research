# The Universal mod-2w Congruence Dichotomy for Canonical Trace Colength in <x-d, x-w, ..., x+w>

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25467836](https://doi.org/10.5281/zenodo.25467836) · [All versions: 10.5281/zenodo.25467835](https://doi.org/10.5281/zenodo.25467835) · [Zenodo record](https://zenodo.org/records/25467836)

**Keywords:** numerical semigroup, canonical trace, colength, congruence dichotomy, minimal generators, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For integers w ≥ 1, d ≥ w + 1, and p ≥ 4, set x = pd + 2 and consider the (2w + 2)-generator numerical semigroup S_(w)(p, d) = ⟨x − d, x − w, x − w + 1, …, x + w⟩. Previous work at radius w = 1 uncovered a sharp parity dichotomy in the canonical trace colength colen (S₁(p, d)) = |S₁(p, d) tr (S₁(p, d))|: as p advances by the natural period T = d + 1, the colength has slope 0 for odd d (and d = 2) and slope d for even d ≥ 4. Here we show that this parity dichotomy is the w = 1 shadow of a universal mod-2w congruence law. Across all tested radii w ∈ {1, 2, 3, 4}, the period-T slope (T = d + w) equals 0 if and only if d = w + 1 or 2w ∣ (d + w − 2), and equals d otherwise. Furthermore, on the bounded branch d ≡ 0 (mod 4) at radius w = 2, the period halves to T_(h) = (d + 2)/2, the colength traces the exact symmetric triangle (d-2)/(2)min(k, T_h - k) (attaining Gorenstein symmetry once per half-period), and the minimal generator count μ(tr (S₂(p, d))) lies strictly in {1, 5, 6, 7}. All claims are certified by a pure-integer bitmask verifier across eight independent gates.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-mod-2w-congruence-dichotomy-canonical-reproduction-1.0.0.zip |  | `58bdedf5a8c11ff410c79f9544e4e198acb0c7dd05c980e79c5f40d6d985b831` | [Zenodo](https://zenodo.org/records/25467836/files/universal-mod-2w-congruence-dichotomy-canonical-reproduction-1.0.0.zip?download=1) |
| Jung_2026_universal-mod-2w-congruence-dichotomy-canonical.pdf |  | `9fe72bea13241ace8242754abb53ad11bae95c90ce69dda07d597ee041f2f7b7` | [Zenodo](https://zenodo.org/records/25467836/files/Jung_2026_universal-mod-2w-congruence-dichotomy-canonical.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq67.py` (-ISB, -ISBO): `SUMMARY: 8/8 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467836](https://doi.org/10.5281/zenodo.25467836) |

## Cite

```bibtex
@misc{jung25467835,
  author = {Jung, Henry Chan},
  title = {The Universal mod-2w Congruence Dichotomy for Canonical Trace Colength in <x-d, x-w, ..., x+w>},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467836}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

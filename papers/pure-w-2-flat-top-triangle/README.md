# Flat-top triangles and nested midpoint waves in shifted interval semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25843665](https://doi.org/10.5281/zenodo.25843665) · [All versions: 10.5281/zenodo.25468162](https://doi.org/10.5281/zenodo.25468162) · [Zenodo record](https://zenodo.org/records/25843665)

**Keywords:** numerical semigroups, canonical trace ideal, Gorenstein zero, midpoint wave, colength, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Along the bounded branches d = 2 − w + 2wm (m ≥ 1) of the numerical semigroup family S_(w, 2)(p, d) = ⟨x − d, x − w, …, x + w⟩ with x = pd + 2 and even period T = d + w = 2(wm + 1), prior work unified the Gorenstein zero anchor onto the w-independent congruence r₀ ≡ 1 − 2m (mod T) for m ≤ 3 and observed that the odd-w midpoint peak splits from a single tower (μ = 4w + 2) at m = 2 into twin peaks flanking a central crater (μ = 3w) at m = 3. Here we advance to m = 4 (extending the m ≤ 3 companion study at doi:10.5281/zenodo.25468127) and certify by exact computation four structural laws on the verified ranges at p = 2T + r (0 ≤ r < T). First, r₀ ≡ 1 − 2m (mod T) continues to hold across m ∈ {1, 2, 3, 4} for w ∈ {2, 3} (with antipodal zero r₀ + T/2 for w = 2), and an isolated check at (w, m) = (4, 4) confirms the zero pair (27, 10). Second, at w = 2 the entire half-period colength profile obeys the flat-top triangle formula colen (k) = (2m − 1)min (k, T_(h) − k) for all 0 ≤ k < T_(h) = 2m + 1 and m ∈ {1, 2, 3, 4} (24 checked points). Third, at w = 3 the midpoint generator profile grows by exact nesting: as m steps through 2, 3, 4, the centered μ-window expands symmetrically from [8, 14, 8] to [8, 14, 9, 14, 8] to [8, 14, 9, 18, 9, 14, 8], preserving the outer motif [14, 9] verbatim while alternating between a central peak (even m) and a central crater (odd m). Fourth, the w = 3 initial ramp colen (k) = (3m − 2)k (0 ≤ k ≤ m) and post-peak drop values at k = m + 1 are certified across m ∈ {2, 3, 4}. All claims are checked by a standalone pure-integer Python script (7/7 gates, 22 sub-items) with zero floating-point operations, Python 3.9+ compatibility, and a failing negative control.

Open question. Closed form of the nested tower for m ≥ 6 and general odd w. Determine whether the w = 3 nested wave continues verbatim at m = 6 and find the general closed form for even-m peaks and odd-m craters.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_pure-w-2-flat-top-triangle.pdf |  | `87a5055a2b3a19ef0c886faf4ea419712042132e9b6f75ebd15abebb76711038` | [Zenodo](https://zenodo.org/records/25843665/files/Jung_2026_pure-w-2-flat-top-triangle.pdf?download=1) |
| pure-w-2-flat-top-triangle-reproduction-1.0.1.zip |  | `a35c02e1b349690b3f8170e2e806a2b448e1fb747baad5f74807ab3ecce842f1` | [Zenodo](https://zenodo.org/records/25843665/files/pure-w-2-flat-top-triangle-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq71.py` (-ISB, -ISBO): `SUMMARY: 7/7 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25843665](https://doi.org/10.5281/zenodo.25843665) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468163](https://doi.org/10.5281/zenodo.25468163) |

## Cite

```bibtex
@misc{jung25468162,
  author = {Jung, Henry Chan},
  title = {Flat-top triangles and nested midpoint waves in shifted interval semigroups},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25843665}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

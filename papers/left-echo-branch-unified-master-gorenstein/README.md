# The Left Echo Branch, Unified Master Gorenstein Wave, and Colength Saturation at pL = 7

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25835583](https://doi.org/10.5281/zenodo.25835583) · [All versions: 10.5281/zenodo.25469209](https://doi.org/10.5281/zenodo.25469209) · [Zenodo record](https://zenodo.org/records/25835583)

**Keywords:** numerical semigroup, canonical trace ideal, residue, pseudo-Frobenius set, Gorenstein symmetry, saturation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the Master Gorenstein Wave of the odd-w almost-interval numerical semigroup family S_(w, 2)(p_(j), d) = ⟨x_(j) − d, x_(j) − w, …, x_(j) + w⟩ (d = 2 − w + 2wm, T = d + w, x_(j) = p_(j)d + 2) from the right echo ladder j_(R)(k) = 2(k + 1)m to the left echo ladder j_(L)(k) = −2km (k = k^(*) + s_(L), k^(*) = (w − 1)/2) over all positive-index sites p_(j_(L)) > 1. First, across the verified domain (w, m) ∈ {3, 5, 7} × {2, …, 7} together with w = 9, 2 ≤ m ≤ 9 (328 left-branch semigroups), both ladders unify into a single arithmetic progression p_(n) = p₀ + 2nm (n ∈ ℤ, p_(n) > 1) via the phase map s_(R) ≡ P − w − s_(L) (mod P) (P = mw + 1): at every tested left-branch semigroup, the trace-ideal generator count μ_(tr, L), Cohen–Macaulay type t_(L), shifted pseudo-Frobenius set PF₀, and Frobenius congruence F ≡ R(w, m) (mod e) match the right branch (with R(w, m) > e occurring at p_(L) = 7 once m ≥ 7). Second, we prove algebraically for all odd w ≥ 3 and m ≥ 2 the exact left-branch boundary dichotomy: since p_(L)(s_(L)) = 7 + 2m(2w − 1 − s_(L)), for m = 2 the ladder reaches a Gorenstein node at s_(L)^(*) = w + 1 (p_(L) = 4w − 1) and ends at s_(L, max) = 2w (p_(L) = 3); for every m ≥ 3, it ends at s_(L, max) = 2w − 1 (universal index p_(L) = 7) before reaching s_(L)^(*) = (m − 1)w + 1. Third, on the verified domain and extended saturation checks up to w = 15, m = 12 (44 boundary checks), we observe an exact residue saturation law at p_(L) = 7: while colen_(L) = res(S) = colen_(R)(s_(R)) holds on every tested site with p_(L) > 7 or m ≤ 4, at p_(L) = 7 with m ≥ 5 it locks below the standing-wave value at colen_(L) = 12w + 17 (m = 5, defect 4w + 4) and the m-independent ceiling colen_(L) = 18w − 1 (m ≥ 6, defect (6w − 2)(m − 4)). General claims for all odd w ≥ 3 and m ≥ 2 are stated as conjectures. All verified claims are certified by a standalone pure-integer verifier across 712 checks in 4 gates.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| left-echo-branch-unified-master-gorenstein-reproduction-1.0.1.zip |  | `d4df169f9072407091232f3209662b4d503d9b60ecce35f74c960c9852b2ef6d` | [Zenodo](https://zenodo.org/records/25835583/files/left-echo-branch-unified-master-gorenstein-reproduction-1.0.1.zip?download=1) |
| Jung_2026_left-echo-branch-unified-master-gorenstein.pdf |  | `c8bc0bad82a6476712aac4d2a44027429af101dccc05d40919ee794417be95c5` | [Zenodo](https://zenodo.org/records/25835583/files/Jung_2026_left-echo-branch-unified-master-gorenstein.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq87.py` (-ISB, -ISBO): `RESULT: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25835583](https://doi.org/10.5281/zenodo.25835583) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469210](https://doi.org/10.5281/zenodo.25469210) |

## Cite

```bibtex
@misc{jung25469209,
  author = {Jung, Henry Chan},
  title = {The Left Echo Branch, Unified Master Gorenstein Wave, and Colength Saturation at pL = 7},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25835583}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

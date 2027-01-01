# The Mirror-Gap Wave: Exact Residue Intervals, Empty Shell q = 7, and Ramp-and-Cap Saturation in tr(K(S)) ∖ C(S) at pL = 7

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25829584](https://doi.org/10.5281/zenodo.25829584) · [All versions: 10.5281/zenodo.25469250](https://doi.org/10.5281/zenodo.25469250) · [Zenodo record](https://zenodo.org/records/25829584)

**Keywords:** numerical semigroups, canonical trace ideal, dual ideal, anti-canonical ideal, Apery set, residue intervals, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

At the left colength-saturation boundary p_(L) = 7 of the symmetric-interval numerical semigroup family S = ⟨x − d, x − w, …, x + w⟩ with odd w ≥ 3, d = 2 − w + 2wm, x = p_(L)d + 2, and multiplicity e = x − d, the canonical trace ideal tr (K(S)) = K(S) + (S: K(S)) equals the dual ideal C(S) = (S: K(S)) for m ∈ {4, 5}, then abruptly separates at m = 6 with gap |tr (K(S)) C(S)| = (6w + 2)(m − 6) + 20 across the certified cases. Viewed solely as a total cardinality, the constant 20 at m = 6 appears independent of w, and the linear slope 6w + 2 hides where the newly covered elements sit inside the Apéry set Ap (S, e). We resolve this by decomposing tr (K(S)) C(S) by Apéry shell q = ⌊a_(r)/e⌋. Across all 30 boundary semigroups (w, m) ∈ {3, 5, 7, 9, 11} × {6, 7, 8, 9, 10, 11}, the gap exhibits three exact computational laws: (1) at m = 6, the 20 elements form four contiguous residue intervals in shells q ∈ {3, 4, 5, 6} with the universal w-independent multiplicity vector (3, 6, 6, 5); (2) for every grid value 6 ≤ m ≤ 11, shell q = 7 is empty, splitting the gap into a frozen-ceiling lower block q ∈ {3, 4, 5, 6} and an advancing upper block q ∈ {8, …, m + 1}; and (3) every active shell is a single contiguous residue interval governed by a ramp-and-cap formula with slope 2w and shared ceiling 6w + 2, driven at each step m → m + 1 (6 ≤ m ≤ 10) by the four-shell traveling wave (2w − 3, 2w, 2w, 5) whose mass is identically 6w + 2. Four additional out-of-grid spot checks—(13, 11), (3, 13), (3, 20), and (5, 13)—confirm the shifted index rule when multiples of 7 are skipped. All claims are certified by a pure-integer dual-mode verifier (124/124 checks, zero floating-point operations, zero mismatches).

Open question. Give a direct, finite-free algebraic proof of Computational Theorems (in the paper)– (in the paper) for all odd w ≥ 3 and 6 ≤ m ≤ 12, and of the shifted index law in the Remark for all m ≥ 6: why is every shell with 7 ∣ q empty?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_mirror-gap-wave-exact-residue-intervals.pdf |  | `fcf28317b2166e23de00f15c84e15af541cd99b552089a3b0a752aa0d8db38da` | [Zenodo](https://zenodo.org/records/25829584/files/Jung_2026_mirror-gap-wave-exact-residue-intervals.pdf?download=1) |
| mirror-gap-wave-exact-residue-intervals-reproduction-1.0.3.zip |  | `ace47049b247418c81a02bb06dd5e53bcd490bb10d91886c7de039bf0e9201fa` | [Zenodo](https://zenodo.org/records/25829584/files/mirror-gap-wave-exact-residue-intervals-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mirror_gap_wave.py` (-ISB, -ISBO): `RESULT: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25829584](https://doi.org/10.5281/zenodo.25829584) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678671](https://doi.org/10.5281/zenodo.25678671) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25488822](https://doi.org/10.5281/zenodo.25488822) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469251](https://doi.org/10.5281/zenodo.25469251) |

## Cite

```bibtex
@misc{jung25469250,
  author = {Jung, Henry Chan},
  title = {The Mirror-Gap Wave: Exact Residue Intervals, Empty Shell q = 7, and Ramp-and-Cap Saturation in tr(K(S)) ∖ C(S) at pL = 7},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25829584}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

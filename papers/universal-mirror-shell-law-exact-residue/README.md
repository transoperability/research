# Mirror-Shell Law on the Verified Grid: Empty Shell q = pL, Exact Residue Intervals, and Ramp-and-Cap Saturation Across Odd Left-Branch Echo Levels

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25756807](https://doi.org/10.5281/zenodo.25756807) · [All versions: 10.5281/zenodo.25469275](https://doi.org/10.5281/zenodo.25469275) · [Zenodo record](https://zenodo.org/records/25756807)

**Keywords:** numerical semigroups, canonical trace ideal, inverse ideal, Apery set, mirror shell, trace residue, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, ToT. \textbfMSC 2020: 20M14, 13H10, 13D02

## Abstract

For the numerical semigroup family S(w, m, p_(L)) = ⟨x − d, x − w, x − w + 1, …, x + w⟩ consisting of a symmetric window together with one left generator x − d, with d = 2 − w + 2wm, x = p_(L)d + 2, and multiplicity e = x − d = (p_(L) − 1)d + 2, we extend the p_(L) = 7 mirror-gap phenomenon of the earlier versions of this record (concept DOI 10.5281/zenodo.25469275) across odd left-branch multiplier (echo) levels p_(L) = 2k + 1 ∈ {7, 9, 11, 13} and odd half-widths w ∈ {3, 5, 7}. On the exact verified grid p_(L) − 2 ≤ m ≤ p_(L) + 5, we distinguish the Apéry-representative slice 𝒢_(I)(S) = {r ∈ {0, …, e − 1}: t_(r) ≤ a_(r) < c_(r)} from the full ideal difference tr (K(S)) (S: K(S)), and certify directly via a new Gate 5 that for every residue class (c_(r) − t_(r))/e ∈ {0, 1} with value 1 if and only if r ∈ 𝒢_(I)(S), so that |𝒢_(I)(S)| = |tr (K(S)) (S: K(S))| holds across all 96 checked grid instances. Equality tr (K(S)) = (S: K(S)) holds at m = p_(L) − 2, a nonzero gap appears at m = p_(L) − 1 (this gap tr (K(S)) (S: K(S)) is not the residue res (S) = |S tr (K(S))| of), and the mirror shell q = p_(L) is empty throughout the verified range p_(L) − 1 ≤ m ≤ p_(L) + 5. Within that range, 𝒢_(I)(S) decomposes into exact contiguous residue intervals across the active shells {k, …, p_(L) − 1} ∪ {p_(L) + 1, …, m + 1}; exploratory computations (not certified here) indicate that for larger m ≥ 2p_(L) − 1 the shell set changes (empty shells at multiples of p_(L), occupied shells beyond m + 1; e.g. at (w, p_(L), m) = (3, 7, 20) the empty shells are q = 14, 21 and the total gap is 300, still on the linear formula; noted as an open exploration in Section 4): the linear total-gap law outlives the shell-set law. At onset m = p_(L) − 1, the shell-count vector is the w-independent profile (3, 6, …, 6, 5) with total gap 3p_(L) − 1. Across p_(L) − 1 ≤ m ≤ p_(L) + 5, each unit increment m → m + 1 adds exactly the shared ramp-and-cap ceiling C(w, p_(L)) = (p_(L) − 1)w + 2 = 2kw + 2, yielding |tr (K(S)) (S: K(S))| = C(w, p_(L))(m − p_(L) + 1) + (3p_(L) − 1), and the lower block reaches its cap at m_(sat) = p_(L) − 1 + k = (3p_(L) − 3)/2. All statements—including constant type |PF (S)| = 4 across all 96 grid instances—are certified by a pure-integer verifier using only sys with zero floating-point operations, zero division or modulo operators, strict CLI argument validation, and a data-driven failing --negative control (540/540 pass; 0/540 negative control).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-mirror-shell-law-exact-residue-reproduction-1.0.7.zip |  | `915e00d7deea1b5b4a03b58889e3734b4606570db624569bbe2a68c1975528f2` | [Zenodo](https://zenodo.org/records/25756807/files/universal-mirror-shell-law-exact-residue-reproduction-1.0.7.zip?download=1) |
| Jung_2026_universal-mirror-shell-law-exact-residue.pdf |  | `39fcf7d8882422250f7f4a1c675d65e54db47b9f8b911a7d6f1677d388db2ff9` | [Zenodo](https://zenodo.org/records/25756807/files/Jung_2026_universal-mirror-shell-law-exact-residue.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mirror_shell.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25756807](https://doi.org/10.5281/zenodo.25756807) |
| 1.0.6 | 2026-12-26 | [10.5281/zenodo.25633799](https://doi.org/10.5281/zenodo.25633799) |
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25620806](https://doi.org/10.5281/zenodo.25620806) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25616394](https://doi.org/10.5281/zenodo.25616394) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25604629](https://doi.org/10.5281/zenodo.25604629) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553762](https://doi.org/10.5281/zenodo.25553762) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510763](https://doi.org/10.5281/zenodo.25510763) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469276](https://doi.org/10.5281/zenodo.25469276) |

## Cite

```bibtex
@misc{jung25469275,
  author = {Jung, Henry Chan},
  title = {Mirror-Shell Law on the Verified Grid: Empty Shell q = pL, Exact Residue Intervals, and Ramp-and-Cap Saturation Across Odd Left-Branch Echo Levels},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25756807}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

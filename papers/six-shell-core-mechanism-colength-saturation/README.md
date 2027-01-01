# The Six-Shell Core Mechanism of Colength Saturation at pL = 7

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25835630](https://doi.org/10.5281/zenodo.25835630) · [All versions: 10.5281/zenodo.25469229](https://doi.org/10.5281/zenodo.25469229) · [Zenodo record](https://zenodo.org/records/25835630)

**Keywords:** numerical semigroup, canonical trace ideal, inverse ideal, residue, saturation, Apery set, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

We certify the six-shell Apéry structure underlying the colength saturation law at the universal left-branch boundary p_(L) = 7 (s_(L) = 2w − 1) of the odd-w almost-interval numerical semigroup family S_(w, 2)(p_(j), d) = ⟨x_(j) − d, x_(j) − w, …, x_(j) + w⟩ (d = 2 − w + 2wm, x_(j) = p_(j)d + 2). First, we give a three-line algebraic proof that p_(L) = 7 identically for all odd w ≥ 3 and all m ≥ 1. Decomposing both the canonical trace complement S tr(K(S)) (whose size is the residue res(S) of Herzog–Hibi–Stamate) and the inverse-ideal complement S (S: K(S)) into Apéry shells q = ⌊v/e⌋ (v ∈ Ap(S, e)), we certify three exact structural laws across the 24 boundary semigroups (w, m) ∈ {3, 5, 7, 9} × {4, 5, 6, 7, 8, 9}. First, every missing element in both complements has unit jump exactly e, so both colengths reduce to exact shell counts, and every certified semigroup has Cohen–Macaulay type |PF(S)| = 4. Second, the inverse-ideal colength grows linearly across the certified range as |S (S: K(S))| = (6w + 2)(m − 4) + 6w + 15, while the two ideals coincide (tr(K(S)) = (S: K(S))) for m ∈ {4, 5} and separate strictly for every certified m ∈ {6, 7, 8, 9} with exact gap |tr(K(S)) (S: K(S))| = (6w + 2)(m − 6) + 20. Third, every element of S tr(K(S)) is confined strictly to the six lowest shells q ∈ {0, 1, 2, 3, 4, 5}, locking onto the m-independent vector (1, 2w + 1, 4w + 1, 6w − 2, 4w − 1, 2w − 1) of sum 18w − 1 for every certified m ∈ {6, 7, 8, 9}. At m = 6, the first gap of size 20 is distributed as (3, 6, 6, 5) across shells q ∈ {3, 4, 5, 6}, independently of w. All laws also hold on an extended grid over odd w ≤ 15 and m ≤ 15 (84 cases, 180/180 checks passed in 5 gates), and we conjecture them for all odd w ≥ 3 and all m ≥ 4.

Open question. Analytical proof of the shell counts: Derive each entry of (1, 2w + 1, 4w + 1, 6w − 2, 4w − 1, 2w − 1) directly from the four-element pseudo-Frobenius set PF(S) and the minimal representations of the lowest six Apéry shells at p_(L) = 7, promoting Conjecture (in the paper) to a theorem.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_six-shell-core-mechanism-colength-saturation.pdf |  | `d0307e9175ccf038115e16b6059907ffbb4c5eafd4cdc1937bb9860ce837c65f` | [Zenodo](https://zenodo.org/records/25835630/files/Jung_2026_six-shell-core-mechanism-colength-saturation.pdf?download=1) |
| six-shell-core-mechanism-colength-saturation-reproduction-1.0.1.zip |  | `d3ecb1f35683c271bf0a64d9741c22d7e230e1dfc3a2e750ed331f552378358b` | [Zenodo](https://zenodo.org/records/25835630/files/six-shell-core-mechanism-colength-saturation-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq88.py` (-ISB, -ISBO): `RESULT: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25835630](https://doi.org/10.5281/zenodo.25835630) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469230](https://doi.org/10.5281/zenodo.25469230) |

## Cite

```bibtex
@misc{jung25469229,
  author = {Jung, Henry Chan},
  title = {The Six-Shell Core Mechanism of Colength Saturation at pL = 7},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25835630}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

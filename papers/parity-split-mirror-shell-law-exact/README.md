# The Parity-Split Mirror-Shell Law: Exact Classification Across Both Even and Odd Echo Levels and Window Half-Widths

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25469299](https://doi.org/10.5281/zenodo.25469299) · [All versions: 10.5281/zenodo.25469298](https://doi.org/10.5281/zenodo.25469298) · [Zenodo record](https://zenodo.org/records/25469299)

**Keywords:** numerical semigroups, canonical trace ideal, conductor ideal, parity dichotomy, mirror shell, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve the parity question left open by OQ90 for the symmetric-window numerical semigroup family S(w, m, p_(L)) = ⟨x − w, x − w + 1, …, x + w⟩ with d = 2 − w + 2wm, x = p_(L)d + 2, and shell modulus e = x − d = (p_(L) − 1)d + 2, covering all four parity combinations of w ≥ 3 and p_(L) ≥ 6. Across the full verified grid (w ∈ {3, 4, 5, 6, 7}, p_(L) ∈ {6, 7, 8, 9, 10, 11}, p_(L) − 2 ≤ m ≤ p_(L) + 4), the empty mirror shell q = p_(L), the onset threshold m = p_(L) − 1, the single-interval contiguity of every active shell, the shared ceiling C(w, p_(L)) = (p_(L) − 1)w + 2, and the linear step increment C(w, p_(L)) are completely independent of both parities. By contrast, the onset profile, upper-block activation step, and lower-block offset split strictly by the parity ρ = p_(L) mod 2 ∈ {0, 1} (and never by the parity of w): at onset m = p_(L) − 1, the total gap obeys the unified law I(p_(L)) = 3p_(L) − 6 + 5ρ, jumping from the uniform even profile (6, …, 6) (with q = p_(L) − 1 empty) to the odd profile (3, 6, …, 6, 5) by an exact shift of 5. A standalone pure-integer verifier importing only sys certifies all 750/750 checks with zero floating-point operations, zero division or modulo operators, and a strict --negative control (0/750).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_parity-split-mirror-shell-law-exact.pdf](Jung_2026_parity-split-mirror-shell-law-exact.pdf) | 323,073 | `193682c3415e21b5ac901d26517853134e55aba949adce61629f5f12a8c2067a` | [Zenodo](https://zenodo.org/records/25469299/files/Jung_2026_parity-split-mirror-shell-law-exact.pdf?download=1) |
| parity-split-mirror-shell-law-exact-reproduction-1.0.0.zip | 568,956 | `6d969a32505b29363f377037a6e26418f1dddaf843889e08ab49bc272738ccea` | [Zenodo](https://zenodo.org/records/25469299/files/parity-split-mirror-shell-law-exact-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq91.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469299](https://doi.org/10.5281/zenodo.25469299) |

## Cite

```bibtex
@misc{jung25469298,
  author = {Jung, Henry Chan},
  title = {The Parity-Split Mirror-Shell Law: Exact Classification Across Both Even and Odd Echo Levels and Window Half-Widths},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25469299}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

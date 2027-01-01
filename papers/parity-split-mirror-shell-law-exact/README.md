# The Parity-Split Mirror-Shell Law for the e-Relative Shell Statistic Across Even and Odd Echo Levels and Window Half-Widths

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25833490](https://doi.org/10.5281/zenodo.25833490) · [All versions: 10.5281/zenodo.25469298](https://doi.org/10.5281/zenodo.25469298) · [Zenodo record](https://zenodo.org/records/25833490)

**Keywords:** numerical semigroups, e-relative shell statistic, parity dichotomy, mirror shell, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, $e$-relative shell statistic

## Abstract

We classify the parity structure of the e-relative shell statistic 𝒢 (defined carefully in Section 1; not the ideal difference tr (K(S)) C(S), because the modulus e = x − d lies strictly below the minimal generator x − w and hence e ∉ S) for the symmetric-window numerical semigroup family S(w, m, p_(L)) = ⟨x − w, x − w + 1, …, x + w⟩ with d = 2 − w + 2wm, x = p_(L)d + 2, echo level p_(L) ≥ 6, and shell modulus e = x − d = (p_(L) − 1)d + 2, across all four parity combinations on the verified grid w ∈ {3, 4, 5, 6, 7}, p_(L) ∈ {6, 7, 8, 9, 10, 11}, and p_(L) − 2 ≤ m ≤ p_(L) + 4. On this grid (where every active case satisfies the boundary m − p_(L) ≤ 2k − 1 with k = ⌊p_(L)/2⌋), the empty mirror shell q = p_(L), the onset threshold m = p_(L) − 1 (where |𝒢| = 0 at m = p_(L) − 2), the single-interval contiguity of every active shell, the ceiling formula C(w, p_(L)) = (p_(L) − 1)w + 2 (same form for both parities), and the linear step increment C(w, p_(L)) do not depend on either parity. By contrast, the onset profile, upper-block activation step, and lower-block offset split strictly by the parity ρ = p_(L) mod 2 ∈ {0, 1} (and never by the parity of w): at onset m = p_(L) − 1, the total count obeys I(p_(L)) = 3p_(L) − 6 + 5ρ, shifting from the even profile (6, …, 6) (with q = p_(L) − 1 empty) to the odd profile (3, 6, …, 6, 5) by the parity offset 5 at the same linear term 3p_(L) − 6 (so I(2k + 1) − I(2k) = 8 at equal k). A standalone pure-integer verifier importing only sys certifies all 750/750 checks with zero floating-point operations, zero division or modulo operators, and a non-hardcoded --negative control (45/750, reflecting 45 vacuous empty-upper cases in G3; exit code 1).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_parity-split-mirror-shell-law-exact.pdf |  | `ac5580cc067ba50313dc1ace390be5217f6078438c517e17bf0cd8fdfd3218bb` | [Zenodo](https://zenodo.org/records/25833490/files/Jung_2026_parity-split-mirror-shell-law-exact.pdf?download=1) |
| parity-split-mirror-shell-law-exact-reproduction-1.0.1.zip |  | `6676d4f04205f654f6ebdbf287296d5fd8dd026d85a8355be7926f1a719869a6` | [Zenodo](https://zenodo.org/records/25833490/files/parity-split-mirror-shell-law-exact-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq91.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25833490](https://doi.org/10.5281/zenodo.25833490) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469299](https://doi.org/10.5281/zenodo.25469299) |

## Cite

```bibtex
@misc{jung25469298,
  author = {Jung, Henry Chan},
  title = {The Parity-Split Mirror-Shell Law for the e-Relative Shell Statistic Across Even and Odd Echo Levels and Window Half-Widths},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25833490}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

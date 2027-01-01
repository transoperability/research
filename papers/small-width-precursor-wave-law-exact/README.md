# The Small-Width Precursor Wave Law: Exact Mirror-Shell Classification at w = 1 and w = 2

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25830785](https://doi.org/10.5281/zenodo.25830785) · [All versions: 10.5281/zenodo.25469325](https://doi.org/10.5281/zenodo.25469325) · [Zenodo record](https://zenodo.org/records/25830785)

**Keywords:** numerical semigroups, canonical trace ideal, dual of the canonical ideal, precursor wave, sum parity, mirror shell, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study the small-width regime of the family S(w, m, p_(L)) = ⟨x − d, x − w, x − w + 1, …, x + w⟩ with d = 2 − w + 2wm, x = p_(L)d + 2, and multiplicity (shell modulus) e = x − d = (p_(L) − 1)d + 2, and determine by exact computation the residue-shell decomposition of tr (K(S)) C(S) at the widths w = 1 and w = 2 on the grid w = 2, 7 ≤ p_(L) ≤ 12 and w = 1, 9 ≤ p_(L) ≤ 13, with m₀ − 1 ≤ m ≤ p_(L) + 4. While the empty mirror shell q = p_(L), the single-interval contiguity of every active shell, the right endpoints, and the shared ceiling/step increment C(w, p_(L)) = (p_(L) − 1)w + 2 all persist verbatim down to w = 1, two striking new phenomena appear: (i) the threshold of the final uninterrupted gap regime shifts earlier to m₀(w, p_(L)) = p_(L) − (4 − w) (one step early at w = 2 and two steps early at w = 1, measured against the reference value p_(L) − 1; see Remark for w = 3 checks on 7 ≤ p_(L) ≤ 12, while w ≥ 4 remain unproved reference values): on the verified grid the gap vanishes at m = m₀ − 1 and is positive for every m ≥ m₀ in range, although it can also be positive at smaller m (for instance |G| = 10 at (w, p_(L), m) = (1, 9, 1)), and (ii) the governing parity switches from p_(L) mod 2 alone to the sum parity σ = (w + p_(L)) mod 2 ∈ {0, 1}. On this grid, from m₀ onward the total gap obeys the unified linear law |G| = C(w, p_(L))(m − m₀) + (p_(L) + 2 − w − σ); a general proof is open. A standalone pure-integer verifier importing only sys certifies all 339/339 checks with zero floating-point operations, zero division or modulo operators, and a strict --negative control (0/339).

Open question. Widths w ≥ 4 and a general proof. Determine and prove the onset step for w ≥ 4 (and prove the w = 3 linear law observed in Remark (in the paper) as well as Theorem (in the paper) for all p_(L)), explaining how the governing parity behaves across widths.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| small-width-precursor-wave-law-exact-reproduction-1.0.6.zip |  | `68f4f3678ab8c64a03bc6e3f83d26cfe66aeff70ddb3eeb9374d5e0f6937d37d` | [Zenodo](https://zenodo.org/records/25830785/files/small-width-precursor-wave-law-exact-reproduction-1.0.6.zip?download=1) |
| Jung_2026_small-width-precursor-wave-law-exact.pdf |  | `b313c75f5d3e9d7994a6f3945dad80df26dbd90644866e495d3a294222971c80` | [Zenodo](https://zenodo.org/records/25830785/files/Jung_2026_small-width-precursor-wave-law-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq92.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25830785](https://doi.org/10.5281/zenodo.25830785) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25693856](https://doi.org/10.5281/zenodo.25693856) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25690114](https://doi.org/10.5281/zenodo.25690114) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25684820](https://doi.org/10.5281/zenodo.25684820) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678697](https://doi.org/10.5281/zenodo.25678697) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25481478](https://doi.org/10.5281/zenodo.25481478) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469326](https://doi.org/10.5281/zenodo.25469326) |

## Cite

```bibtex
@misc{jung25469325,
  author = {Jung, Henry Chan},
  title = {The Small-Width Precursor Wave Law: Exact Mirror-Shell Classification at w = 1 and w = 2},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25830785}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

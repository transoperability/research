# The Unified Mirror-Shell Theorem Across All Window Half-Widths: Precursor and Plateau Regimes with Empty Shell q = pL

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25827173](https://doi.org/10.5281/zenodo.25827173) · [All versions: 10.5281/zenodo.25469357](https://doi.org/10.5281/zenodo.25469357) · [Zenodo record](https://zenodo.org/records/25827173)

**Keywords:** numerical semigroups, Apery set, modulus-e residue gap, mirror shell, residue intervals, unified classification, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, modulus-$e$ residue gap

## Abstract

We unify our prior residue-shell classifications for the modulus-e residue gap 𝒢_(e) = {r ∈ {0, …, e − 1}: t_(r) = a_(r) < c_(r)} of the symmetric interval numerical semigroup family S(w, m, p_(L)) = ⟨x − w, …, x + w⟩ (with d = 2 − w + 2wm, x = p_(L)d + 2, modulus e = x − d ∉ S, and multiplicity μ = x − w), anchored to the augmented numerical semigroup T = ⟨S, e⟩ = S + eℕ, where a_(r) = min {s ∈ S: s ≡ r (mod e)} and c_(r), t_(r) are defined in Section 2. This set is not the standard trace-minus-conductor gap tr (K(S)) C(S); see Remark. Across all regimes, in the certified range w ∈ {1, …, 7}, admissible p_(L), and m₀ ≤ m ≤ p_(L) + 3 (equivalently u ≤ 2p_(L) − 1 on the certified grid), the mirror shell q = p_(L) is empty, every active shell is a single contiguous interval whose right endpoint is given by the three-case piecewise formula, and the total gap obeys the linear law |𝒢_(e)| = C(w, p_(L))(m − m₀) + I(w, p_(L)) with slope and per-shell ceiling C(w, p_(L)) = (p_(L) − 1)w + 2. At w ∈ {1, 2} the family follows a precursor regime with onset m₀ = p_(L) − (4 − w) governed by σ = (w + p_(L)) mod 2, whereas at w ≥ 3 it locks into a plateau regime with onset m₀ = p_(L) − 1 governed by ρ = p_(L) mod 2. Beyond the certified range, the shell-index formula breaks down when u ≥ 2p_(L) (first occurring at m ≥ p_(L) + 6 in the tested families) because every mirror shell q = jp_(L) is empty and the upper-shell right endpoints wrap modulo e (Remark). A pure-integer verifier using only sys (zero floating-point, division, modulo, or assert) certifies 896/896 checks across 40 parameter families and 214 active instances on the certified grid, while --negative rejects 0/896 controls as expected.

Open question. Analytical proof on the certified range. While the unified formulas in Theorem (in the paper) hold identically across all 896/896 exact checks (w ∈ {1, …, 7}, m₀ ≤ m ≤ p_(L) + 3), a closed-form algebraic proof deriving the Apéry representatives a_(r) and PF_(e) directly for arbitrary w ≥ 1, admissible p_(L), and u ≤ 2p_(L) − 1 remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_unified-mirror-shell-theorem-across-all.pdf |  | `86161967afdabecd88fea35366f75f4bd08af468dd5e3cde02fc28d4557e9ed9` | [Zenodo](https://zenodo.org/records/25827173/files/Jung_2026_unified-mirror-shell-theorem-across-all.pdf?download=1) |
| unified-mirror-shell-theorem-across-all-reproduction-1.0.1.zip |  | `31841866c3b08fdd3b3ac30b3ef7816960a37e42f912a66f6c7e6bdf6c16a803` | [Zenodo](https://zenodo.org/records/25827173/files/unified-mirror-shell-theorem-across-all-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq93.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25827173](https://doi.org/10.5281/zenodo.25827173) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469358](https://doi.org/10.5281/zenodo.25469358) |

## Cite

```bibtex
@misc{jung25469357,
  author = {Jung, Henry Chan},
  title = {The Unified Mirror-Shell Theorem Across All Window Half-Widths: Precursor and Plateau Regimes with Empty Shell q = pL},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25827173}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

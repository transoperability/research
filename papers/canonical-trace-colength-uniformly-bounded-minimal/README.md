# Canonical trace residue of shifted four-generated numerical semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25807845](https://doi.org/10.5281/zenodo.25807845) · [All versions: 10.5281/zenodo.25467789](https://doi.org/10.5281/zenodo.25467789) · [Zenodo record](https://zenodo.org/records/25807845)

**Keywords:** numerical semigroup, canonical trace, residue, colength, minimal generators, parity dichotomy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For integers d ≥ 2 and p ≥ 4, set x = pd + 2 and consider the four-generator numerical semigroup S(p, d) = ⟨x, x − d, x − 1, x + 1⟩. Write p − 3 = q(d + 1) + r with q ≥ 0 and 0 ≤ r ≤ d. We conjecture exact closed-form formulas for all d ≥ 2 and q ≥ 1—and verify them directly by pure-integer bitmask computation across 1,148 instances (d ∈ {2, …, 11} with q ∈ {1, 2, 4, 5, 6, 7}, d ∈ {2, …, 8} with q = 3, and d ∈ {12, …, 27} with q ∈ {1, 2})—for both the canonical trace residue (colength) res (S(p, d)) = |S(p, d) tr (S(p, d))| and the minimal number of generators μ(tr (S(p, d))) as an S(p, d)-module. A parity dichotomy appears in the conjectured residue laws: for d = 2 and every odd d ≥ 3, res (S(p, d)) is (d + 1)-periodic (slope 0 in q), and for every odd d ≥ 3 it is symmetric under r ↔ d + 1 − r for 1 ≤ r ≤ d (for d = 2 it takes the values 1, 0, 1 for r = 0, 1, 2), whereas for every even d ≥ 4, res (S(p, d)) = qd + c₀(d, r) grows linearly with period slope d. The minimal generator count μ(tr (S(p, d))) is conjectured to be (d + 1)-periodic for all d ≥ 2 and uniformly bounded by 9 across the entire family, taking values in {1, 4} for d = 2, {1, 3, 4, 6} for odd d ≥ 3, and {3, 4, 5, 7, 8, 9} for even d ≥ 4. A proof for all (d, q) remains open.

Open question. Analytical proof via Apéry-set parametrization. Provide a direct proof of Conjectures (in the paper) and (in the paper) (and hence Corollary (in the paper)) for all d ≥ 2 and all q ≥ 1 by explicitly describing the maximal elements of Ap (S(p, d), x − d) and the resulting generators of K_(S) and S: K_(S). In particular, identify the Apéry elements responsible for the period slope d when d ≥ 4 is even.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_canonical-trace-colength-uniformly-bounded-minimal.pdf |  | `cb427bc5b98a8bac21ad9db7a582a4ed3f6236b5b0fde5911f469f5f6c321cd7` | [Zenodo](https://zenodo.org/records/25807845/files/Jung_2026_canonical-trace-colength-uniformly-bounded-minimal.pdf?download=1) |
| canonical-trace-colength-uniformly-bounded-minimal-reproduction-1.0.6.zip |  | `0d496d872fe3dc8082d0e1f1f788ef78f9d0faf60f587e7f023a52d0ee83f142` | [Zenodo](https://zenodo.org/records/25807845/files/canonical-trace-colength-uniformly-bounded-minimal-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq65.py` (-ISB, -ISBO): `SUMMARY: 12/12 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25807845](https://doi.org/10.5281/zenodo.25807845) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25779791](https://doi.org/10.5281/zenodo.25779791) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25772810](https://doi.org/10.5281/zenodo.25772810) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25760560](https://doi.org/10.5281/zenodo.25760560) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25492276](https://doi.org/10.5281/zenodo.25492276) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467790](https://doi.org/10.5281/zenodo.25467790) |

## Cite

```bibtex
@misc{jung25467789,
  author = {Jung, Henry Chan},
  title = {Canonical trace residue of shifted four-generated numerical semigroups},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25807845}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Canonical Trace Bitmask, Zero-Trace Locus, and Conjectural Asymptotic Density for ⟨ x, x-d, x-1, x+1⟩

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25616696](https://doi.org/10.5281/zenodo.25616696) · [All versions: 10.5281/zenodo.25467756](https://doi.org/10.5281/zenodo.25467756) · [Zenodo record](https://zenodo.org/records/25616696)

**Keywords:** numerical semigroup, canonical trace, zero-trace locus, conjectural asymptotic density, Cohen-Macaulay type, nearly Gorenstein, B2AGI, Transoperability, Theory of Transoperability, ToT, Cohen--Macaulay type

## Abstract

For integers p ≥ 4 and d ≥ 2, let S(p, d) = ⟨x, x − d, x − 1, x + 1⟩ (x = pd + 2) with minimal generating set G = {x − d, x − 1, x, x + 1} (minimal because 2(x − d) > x + 1, as x = pd + 2 > 2d + 1; gcd (x − 1, x) = 1, so S(p, d) is a numerical semigroup), canonical trace tr (S), and residue r = (p − 3) mod (d + 1) ∈ {0, …, d}. We define the canonical trace bitmask B(p, d) = (1_(x − d ∈ tr (S)), 1_(x − 1 ∈ tr (S)), 1_(x ∈ tr (S)), 1_(x + 1 ∈ tr (S))) ∈ {0, 1}⁴. Using the exact criterion a ∈ tr (S) ⇔ ∃ f ∈ PF (S) such that a + (f − f^(′)) ∈ S for all f^(′) ∈ PF (S), cross-checked independently against the definition tr (S) = K + (S − K), we find a sharp parity dichotomy. The bitmask is derived for d = 2 and r = 0 from the stated shift structure D(p, d) of Section 1 (assumed here without proof) and certified independently by exact integer computation over d ∈ [2, 12], p ∈ [4, 22] (209 pairs) and three full (d + 1)-periods (d ∈ [2, 12], 88 residue tracks), taking eight distinct values: (1, 1, 1, 1) on all of d = 2 and odd-d symmetric pairs; (1, 1, 1, 0), (1, 1, 0, 1), (1, 1, 0, 0), (1, 0, 0, 0), (0, 1, 1, 1), (0, 1, 1, 0) on boundary and interior classes; and (0, 0, 0, 0) on the certified range exclusively on even d ≥ 4 with 2 ≤ r ≤ d − 1. In particular, for odd d ≥ 3 the generator x − d always belongs to tr (S) on the verified range, so no odd-d semigroup is zero-trace (ρ₀(d) = 0). Note that “zero-trace” throughout means generator-disjoint trace (G ∩ tr (S) = ∅), since tr (S) always contains the conductor. On the conjecturally uniform residue classification (beyond the finitely certified grid above), G ∩ tr (S(p, d)) = ∅ if and only if d is even, d ≥ 4, and 2 ≤ r ≤ d − 1 (equivalently d even ≥ 4, t(S) ≥ 3, and p ≢ 2 (mod d + 1)), giving residue density ρ₀(d) = (d − 2)/(d + 1) → 1 for even d ≥ 4 and 0 for odd d ≥ 3. All formulas, distributions, and 13 benchmark witnesses are verified by a pure-integer standard-library script with zero floating-point arithmetic, zero division/modulo operators, and dual-mode reproducibility.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-canonical-trace-bitmask-zero-trace-reproduction-1.0.4.zip |  | `bbd4cbd5b1ec7fed0b7360ea09180fe972d1923ea57c7e14318c534a8abcf8e8` | [Zenodo](https://zenodo.org/records/25616696/files/exact-canonical-trace-bitmask-zero-trace-reproduction-1.0.4.zip?download=1) |
| Jung_2026_exact-canonical-trace-bitmask-zero-trace.pdf |  | `a748b7c10bcccf0aed97e74a115c16bacc84b919c8b4bbff1a875772b300c2f7` | [Zenodo](https://zenodo.org/records/25616696/files/Jung_2026_exact-canonical-trace-bitmask-zero-trace.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq63.py` (-ISB, -ISBO): `SUMMARY: 9/9 PASS (neg=False)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25616696](https://doi.org/10.5281/zenodo.25616696) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25603887](https://doi.org/10.5281/zenodo.25603887) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553540](https://doi.org/10.5281/zenodo.25553540) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510989](https://doi.org/10.5281/zenodo.25510989) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467758](https://doi.org/10.5281/zenodo.25467758) |

## Cite

```bibtex
@misc{jung25467756,
  author = {Jung, Henry Chan},
  title = {Canonical Trace Bitmask, Zero-Trace Locus, and Conjectural Asymptotic Density for ⟨ x, x-d, x-1, x+1⟩},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25616696}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

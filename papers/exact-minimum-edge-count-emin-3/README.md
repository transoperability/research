# Exact Minimum Edge Count emin(3)=16 and Non-Monotone Base-Order Collapse for Uniform Blow-Up Defect Ratios of C4-Free Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25445330](https://doi.org/10.5281/zenodo.25445330) · [All versions: 10.5281/zenodo.25445329](https://doi.org/10.5281/zenodo.25445329) · [Zenodo record](https://zenodo.org/records/25445330)

**Keywords:** neighborhood-supported weightings, C4-free graphs, unbalanced graph blow-up, defect ratio, uniform weights, unimodality, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_4$-free graphs, total positivity

## Abstract

For an unbalanced blow-up G(k) of a finite simple loopless connected C₄-free graph G = (V, E) with minimum degree δ(G) ≥ 1, the defect ratio R_(G, k)(â) = D_(twin)(â)/D_(block)(â) under uniform two-valued weights k ∈ {1, c}^(V) exhibits non-monotonicity starting at c_(min) = 3, with exact minimum base order n_(min)(3) = 14 attained by two extremal 14-vertex witnesses: the support-minimal graph G₁₄^((a)) (|A| = 8, |B| = 6, 18 edges) and the B-minimal graph G₁₄^((b)) (|A| = 9, |B| = 5, 16 edges). Two natural questions remained open: whether 16 is the global minimum edge count e_(min)(3) over all base orders n ≥ 14, and how the minimum base order n_(min)(c) behaves as c increases past 3. We resolve the first question completely and show a striking collapse in the second. First, we prove that every non-monotone connected C₄-free instance with k ∈ {1, 3}^(V) satisfies e(G) ≥ 16 unconditionally (and e(G) ≥ 18 whenever the inflated support A is an independent set), establishing global edge-minimality of both G₁₄^((b)) and G₁₄^((a)). Second, we disprove the expectation that n_(min)(c) remains at least 14 by constructing explicit connected C₄-free witnesses showing n_(min)(4) ≤ 12 (G₁₂⁽⁴⁾, 14 edges), n_(min)(5) ≤ 11 (G₁₁⁽⁵⁾, 11 edges, symmetric R(2) = R(4) = 68/35), and n_(min)(10) ≤ 9 (T₉⁽¹⁰⁾, an 8-edge tree). Third, using exact shifted forward-difference polynomials Δ(â + 3) with strictly positive integer coefficients, we prove global strict U-shaped unimodality on all of ℤ_(≥ 2) for all three witnesses.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-minimum-edge-count-emin-3.pdf |  | `845755663857e86d7b62758a3194fe89ce0ba7be9be647246e63dea3296c8294` | [Zenodo](https://zenodo.org/records/25445330/files/Jung_2026_exact-minimum-edge-count-emin-3.pdf?download=1) |
| exact-minimum-edge-count-emin-3-reproduction-1.0.0.zip |  | `52b9a9843a14366ccadcda892a5205fac99b19e9076ae0e9fc78d855569e35fe` | [Zenodo](https://zenodo.org/records/25445330/files/exact-minimum-edge-count-emin-3-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h112.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h112.py` (-ISB, -ISBO): `E_MIN_C3=16 E_MIN_IND_A_C3=18 N_MIN_C4_LE=12 G12_4_R3=37/24 N_MIN_C5_LE=11 G11_5_R3=202/105 N_MIN_C10_LE=9 T9_10_E=8 T9_`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25445330](https://doi.org/10.5281/zenodo.25445330) |

## Cite

```bibtex
@misc{jung25445329,
  author = {Jung, Henry Chan},
  title = {Exact Minimum Edge Count emin(3)=16 and Non-Monotone Base-Order Collapse for Uniform Blow-Up Defect Ratios of C4-Free Graphs},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25445330}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# The Exact 5t/3 Triangle Threshold and (2m-1)t Clique Threshold for Pairwise Crossing Cuts Under Tree Packing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25438762](https://doi.org/10.5281/zenodo.25438762) · [All versions: 10.5281/zenodo.25421484](https://doi.org/10.5281/zenodo.25421484) · [Zenodo record](https://zenodo.org/records/25438762)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, graph cuts, spanning tree packing, crossing graph, clique number

## Abstract

In a graph G = (V, E) containing t ≥ 1 edge-disjoint spanning trees, Klein, Olver, and Yeoh showed that cuts of size strictly below 3t/2 form a laminar family, and our companion study proved that at the 3t/2 endpoint the crossing graph 𝒳(G) is chordal bipartite (in particular, triangle-free). Here we determine the exact cut-size threshold at which m ≥ 2 pairwise crossing cuts (a clique K_(m) in 𝒳(G)) can first appear. First, we give a short, enumeration-free proof via two-coordinate projection that any three pairwise crossing shores satisfy |δ(S₁)|+|δ(S₂)|+|δ(S₃)| ≥ 5t and hence max_(i)|δ(S_(i))| ≥ ⌈5t/3⌉, realized tightly in simple graphs for every t ≥ 1 (for t = 3, a 35-vertex, 102-edge union of three edge-disjoint spanning trees with |δ(S₁)| = |δ(S₂)| = |δ(S₃)| = 5, clarifying that retaining the five full reservoir cliques K₇ plus the 12 cross-clique edges yields 117 edges). Second, we extend the exact sum bound to all m ≥ 2: any m pairwise crossing shores satisfy ∑_i=1^m |δ(S_i)| ≥ (2m-1)t and max_(i)|δ(S_(i))| ≥ ⌈(2m − 1)t/m⌉ = 2t − ⌊t/m⌋, realized tightly in simple graphs for every m ≥ 2 and t ≥ 1 by an explicit (m + 2)-region cyclic Walecki construction. Consequently, for any family of cuts of size at most L with t ≤ L < 2t, the crossing graph has clique number at most ⌊t/(2t − L)⌋, sharp whenever this bound is at least 2. All finite witnesses for 2 ≤ m ≤ 9 and 1 ≤ t ≤ 10 (80 positive simple graphs and 80 missing-overlap controls), the 99-configuration three-shore census, and the clique-number corollary are verified by a standalone pure-integer script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-5t-3-triangle-threshold-pairwise.pdf](Jung_2026_exact-5t-3-triangle-threshold-pairwise.pdf) | 108,464 | `3dabd9c96064cad995db2edc4fadaab1c1d89bb6a00c6ff2ced4e29e210d7d11` | [Zenodo](https://zenodo.org/records/25438762/files/Jung_2026_exact-5t-3-triangle-threshold-pairwise.pdf?download=1) |
| exact-5t-3-triangle-threshold-pairwise-reproduction-1.0.1.zip | 136,639 | `06fd40ce2238ab4023c2fba79c32916f9584bfbbc26c971d3bd3b3a1d985b6ac` | [Zenodo](https://zenodo.org/records/25438762/files/exact-5t-3-triangle-threshold-pairwise-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_clique_threshold.py` (-ISB, -ISBO): `PASS 84/84: venn=(99,26,m4=6,m5=5) witnesses=80 controls=80 anchor_3_3=(V=35,E_union=102,E_full=117,cuts=[5, 5, 5]) anch`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25438762](https://doi.org/10.5281/zenodo.25438762) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25421485](https://doi.org/10.5281/zenodo.25421485) |

## Cite

```bibtex
@misc{jung25421484,
  author = {Jung, Henry Chan},
  title = {The Exact 5t/3 Triangle Threshold and (2m-1)t Clique Threshold for Pairwise Crossing Cuts Under Tree Packing},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25438762}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

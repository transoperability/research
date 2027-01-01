# Direct Leaf-Pair Extension for Subcubic Spanning Trees under Ore's Condition

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25860684](https://doi.org/10.5281/zenodo.25860684) · [All versions: 10.5281/zenodo.25818679](https://doi.org/10.5281/zenodo.25818679) · [Zenodo record](https://zenodo.org/records/25860684)

**Keywords:** subcubic spanning trees, prescribed odd-degree vertices, Ore condition, leaf-pair extension, graph theory, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Wang and Wu proved that a graph G of order n ≥ 2 admits a subcubic spanning tree with prescribed odd-degree set S (property (T): d_(T)(v) ∈ {1, 3} for v ∈ S and d_(T)(v) = 2 for v ∉ S) whenever d_(G)(x) + d_(G)(y) ≥ n + 1 holds for every nonadjacent pair and every pair in S (condition (D)), and asked in Question 4.2 whether the pure Ore nonedge condition suffices for arbitrary nonempty even S. While independent proofs of Question 4.2 exist, this paper contributes an independent, direct extension mechanism—the Leaf-Pair c-Split Direct Extension Theorem—not found in a limited search of the cited preprints. Consistent with Wang and Wu’s Section 4.2 remark that condition (D) is used on adjacent pairs only in Lemma 3.2, a line-by-line check of Section 2 confirms that every invocation for n ≥ 3 occurs on a nonadjacent pair (with n = 2 giving G = K₂ directly). For every nonspanning admissible tree T with r = |R_(T)| ≥ 2 omitted vertices, we prove that there exists a direct two-vertex extension T^(′) on V(T) ∪ {y, z} with symmetric difference 𝒟(T, T^(′)) ≤ 6 and zero same-order e(R_(T))-reduction steps, eliminating Lemma 3.2, Lemma 3.3, and Proposition 3.4 of and showing that the whole construction runs in O(n³) time (Proposition). We construct explicit separation witnesses W₁₂ and W₁₈ violating (D) on adjacent omitted pairs with zero Lemma 3.2 replacements and zero admissible two-vertex extensions of symmetric difference 𝒟 ≤ 4, yet closing via a single 𝒟 = 6 split, showing that the constant 6 is best possible. We also give an explicit cut-counting proof that H_(n) = K₂ ∨ (K_(⌊(n − 2)/2⌋) ⊔ K_(⌈(n − 2)/2⌉)) (n ≥ 4), the balanced member of Loevseth’s sharpness family, establishes sharpness of n + 1 at s = 2. A standalone pure-integer verifier (with zero assert statements so -O runs all checks) confirms the finite exhaustions, witnesses, 𝒟 ≤ 4 optimality checks, sharpness bounds, and 100 deterministic edge-minimal stress graphs.

Open question. For each fixed even s = |S| ≥ 4, what is the complete structural characterization of extremal graphs satisfying d_(G)(x) + d_(G)(y) ≥ n on all nonadjacent pairs that fail to admit a spanning tree with property (T)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_direct-leaf-pair-extension-subcubic-spanning.pdf](Jung_2026_direct-leaf-pair-extension-subcubic-spanning.pdf) | 158,532 | `efd2104038c0572a01b34b959396b9b8eba1f5501754ec8041062588ec760486` | [Zenodo](https://zenodo.org/records/25860684/files/Jung_2026_direct-leaf-pair-extension-subcubic-spanning.pdf?download=1) |
| direct-leaf-pair-extension-subcubic-spanning-reproduction-1.0.1.zip | 179,155 | `c24f0c24a80748aa0314512098cec6cf4382e4a0548cd9212a4033ca264dcd98` | [Zenodo](https://zenodo.org/records/25860684/files/direct-leaf-pair-extension-subcubic-spanning-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_ore_subcubic_trees.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_ore_subcubic_trees.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25860684](https://doi.org/10.5281/zenodo.25860684) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25818680](https://doi.org/10.5281/zenodo.25818680) |

## Cite

```bibtex
@misc{jung25818679,
  author = {Jung, Henry Chan},
  title = {Direct Leaf-Pair Extension for Subcubic Spanning Trees under Ore's Condition},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25860684}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

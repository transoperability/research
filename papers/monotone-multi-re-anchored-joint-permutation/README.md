# Monotone Multi-Re-Anchored Joint Permutation Ambient Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25672922](https://doi.org/10.5281/zenodo.25672922) · [All versions: 10.5281/zenodo.25623552](https://doi.org/10.5281/zenodo.25623552) · [Zenodo record](https://zenodo.org/records/25672922)

**Keywords:** weighted graph burning, multi-re-anchored absorption, joint permutation, ambient ball cover, monotone hierarchy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Single-re-anchored joint permutation ambient absorption M_(π)⁽¹⁾(k) improves upon fixed-set joint permutation M_(π)^(joint)(k) by replacing at most one coordinate of 𝒜(k) = (u₁, …, u_(c_(r)), z₁, …, z_(k)) with an external vertex prior to optimizing over S_(c_(r) + k). When two or more disjoint ambient clusters lie outside 𝒜(k) while multiple initial activators are redundant, a single replacement leaves at least one cluster unabsorbed. We generalize single re-anchoring to an arbitrary integer budget q ≥ 0 via the monotone q-re-anchored joint permutation ambient absorption functional M_(π)^((q))(k), focusing on the two-coordinate tier M_(π)⁽²⁾(k). We prove that M_(π)^((q))(k) is monotone non-increasing in both k and q, extends the pointwise dominance hierarchy to nine strictly separable levels, satisfies the soundness bound b_(w)(G) ≤ c_(r) + τ_((q))^(*), and saturates at q ≥ c_(r) + k, where M_(π)^((q))(k) = 0 if and only if b_(w)(G) ≤ c_(r) + k. Pure-integer dual-mode verification (Dijkstra vs. Floyd–Warshall, DIFF=0) constructs a strictly simple 32-vertex weighted graph (explicit edge lists in Section 4) witnessing simultaneous nine-level separation (7 < 9 < 14 < 19 < 20 < 22 < 23 < 24 < 25) at k = 3, and a 9-vertex witness where two-coordinate re-anchoring closes the gap from M_(π)⁽¹⁾(1) = 2 to M_(π)⁽²⁾(1) = 0 with exact burning-number tightness b_(w)(W₂) = 3.

Open question. For fixed (G, T, U, π), define the minimum re-anchoring budget curve q^(*)(k):= min {q ≥ 0: M_(π)^((q))(k) = 0}. How does q^(*)(k) behave as a staircase function of k?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_monotone-multi-re-anchored-joint-permutation.pdf |  | `ff6bc8761bdf5ff2bdce4290d58789d12e4e500dad7da7b352d8529c0c361d0f` | [Zenodo](https://zenodo.org/records/25672922/files/Jung_2026_monotone-multi-re-anchored-joint-permutation.pdf?download=1) |
| monotone-multi-re-anchored-joint-permutation-reproduction-1.0.1.zip |  | `8bccade4e181f684489d112ab18145ee5dc6a842104c49529d39ede2e35b3442` | [Zenodo](https://zenodo.org/records/25672922/files/monotone-multi-re-anchored-joint-permutation-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25672922](https://doi.org/10.5281/zenodo.25672922) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623553](https://doi.org/10.5281/zenodo.25623553) |

## Cite

```bibtex
@misc{jung25623552,
  author = {Jung, Henry Chan},
  title = {Monotone Multi-Re-Anchored Joint Permutation Ambient Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25672922}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

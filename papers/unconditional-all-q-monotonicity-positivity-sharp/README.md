# Unconditional All-q Monotonicity, Positivity, and Sharp Gap for Rényi-2 Multi-Entropy on the Partition Lattice

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-27 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25668098](https://doi.org/10.5281/zenodo.25668098) · [All versions: 10.5281/zenodo.25550811](https://doi.org/10.5281/zenodo.25550811) · [Zenodo record](https://zenodo.org/records/25668098)

**Keywords:** Renyi multi-entropy, multipartite entanglement, partition lattice, monotonicity, Lagrange identity, exact rational verification, Gram matrix, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The Rényi multi-entropy S_(n)^((q)) was conjectured by Gadde, Jain, and collaborators to be monotonically non-increasing under party merging on the partition lattice Π(q) for all integers n > 0 and q > 1. The case n = 2, q = 3 was studied by Penington, Walter, and Witteveen (2023) and proved by Liu, Zhang, Ohyama, Kusuki, and Ryu (2025). Recently, Jansma (2026) disproved the conjecture for every n ≥ 3 and q ≥ 4. We give an independent proof of the n = 2, all-q monotonicity and positivity statements on Π(q) (an earlier public record by Eriksson, December 17, 2026, claims the same n = 2, all-q statements via a positive semidefinite cut operator): for every integer q ≥ 3, every finite-dimensional Hilbert space ℋ₁ ⊗ ⋯ ⊗ ℋ_(q), and every nonzero pure state |ψ⟩, merging any two parties C and D reduces the fine- and coarse-grained replica partition functions to Tr (B²) and Tr (B), respectively, for a positive semidefinite Gram matrix B = M^(†)M ≽ 0. This yields unconditional positivity Z₂^((q)) > 0 for all q ≥ 2, unconditional monotonicity S₂^((q − 1)) ≤ S₂^((q)) across all of Π(q), an exact Lagrange 2 × 2-minor formula for the gap (Z₂^((q − 1)))² − Z₂^((q)), exact equality characterization rank (M) = 1, and the sharp upper bound on the entropy gap 0 ≤ S₂^((q)) − S₂^((q − 1)) ≤ log min (d_(C), d_(D)). Finally, we record the algebraic marker separating n = 2 from n ≥ 3 in this proof: the cyclic shift operator on ℤ_(n) is Hermitian (an involution) if and only if n = 2, which is where the Hermiticity of K comes from. The finite-dimensional algebraic identities are checked on exact ℚ[i] test cases (q = 3, 4, 5) by two independent pure-rational Python scripts with zero floating-point arithmetic; the universal statements rest on the proofs in the text. A companion pure-Init Lean 4 file formalizes the abstract Gaussian-integer matrix lemmas behind the proof (Lagrange identity, monotonicity, equality case, positivity, Cauchy–Schwarz bounds); the replica-contraction reduction to K and M is proved in the text, not in Lean.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unconditional-all-q-monotonicity-positivity-sharp-reproduction-1.0.5.zip |  | `a3e988d5dbd7e733a2886f7837a824e33c4d0e204b9df25e3c819e812453898e` | [Zenodo](https://zenodo.org/records/25668098/files/unconditional-all-q-monotonicity-positivity-sharp-reproduction-1.0.5.zip?download=1) |
| Jung_2026_unconditional-all-q-monotonicity-positivity-sharp.pdf |  | `87e9cf72e9301f3cb01d5ad27173578e3a1eed7b8878d340aab555571c871fd1` | [Zenodo](https://zenodo.org/records/25668098/files/Jung_2026_unconditional-all-q-monotonicity-positivity-sharp.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Renyi2MultiEntropy.lean`: `'Renyi2MultiEntropy.thm6b_jansma_h01_dichotomy' depends on axioms: [propext, Quot.sound]`
- `einsum_crosscheck.py` (-IB, -IBO): `Bell on CD gap 0.6931471805599453 log2 0.6931471805599453`
- `verify_renyi2_independent_audit.py` (-IB, -IBO): `VERDICT: PASS`
- `verify_renyi2_monotonicity.py` (-IB, -IBO): `INTERNAL_SHA256=85c602a4bbe6a683f9d356b62552054bee229c74c6d3b8750c21fb47bd79110f`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25668098](https://doi.org/10.5281/zenodo.25668098) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25639997](https://doi.org/10.5281/zenodo.25639997) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25627056](https://doi.org/10.5281/zenodo.25627056) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617849](https://doi.org/10.5281/zenodo.25617849) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25610821](https://doi.org/10.5281/zenodo.25610821) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25550812](https://doi.org/10.5281/zenodo.25550812) |

## Cite

```bibtex
@misc{jung25550811,
  author = {Jung, Henry Chan},
  title = {Unconditional All-q Monotonicity, Positivity, and Sharp Gap for Rényi-2 Multi-Entropy on the Partition Lattice},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25668098}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

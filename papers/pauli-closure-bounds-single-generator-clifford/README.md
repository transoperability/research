# Pauli Closure Bounds and Single-Generator Clifford Extensions for Product-Check Quantum Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25867779](https://doi.org/10.5281/zenodo.25867779) · [All versions: 10.5281/zenodo.25867778](https://doi.org/10.5281/zenodo.25867778) · [Zenodo record](https://zenodo.org/records/25867779)

**Keywords:** quantum error-correcting codes, product-check codes, Pauli stabilizer closure, Clifford normalizers, Dickson quadratic forms, Eisenstein integers, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study n-qubit quantum error-correcting codes 𝒱 ⊆ (ℂ²)^(⊗n) realized as joint +1 eigenspaces of closed subgroups G ≤ U(2)^(⊗n) of single-qubit product checks, addressing two open questions raised by Omland (arXiv:2612.50904v1). First, we give a self-contained Pauli-Fourier proof that any ((n, K, d)) code 𝒱 (1 ≤ d ≤ n) with K > K_(P)(n, d) inside a Pauli stabilizer code 𝒲 = Fix(P) satisfies K < (1)/(2) and hence dim 𝒲 ≥ 4K_(P)(n, d), independently establishing the half-filling bound for all Pauli-closure codes of defect ρ(𝒱) ≤ 1. Second, combining this bound with a detected-Pauli transfer lemma, Dickson’s classification of Boolean quadratic forms, and an Eisenstein-integer normal form for order-3 Clifford operators, we prove dim 𝒱 ≤ K_(P)(n, d) for every full code 𝒱 = Fix(G) whose normal Pauli subgroup P has index [G: P] ∈ {2, 3}, across all lengths n ≥ 1 and all distances d ≥ 2. Third, for codes of distance d ≥ 3 and defect ρ(𝒱) ≤ 1, we prove that two axis-type qubits (without flips) or three dihedral qubits sharing an orientation character force either a frozen qubit or a weight-2 Pauli check ±Z_(i)Z_(j) ∈ G. Fourth, for full codes of distance d ≥ 3, projectively equivalent local representations force either singlet freezing or symmetric-subspace confinement, yielding dim 𝒱 ≤ n + 1 for every homogeneous full code Fix(H^(⊗n)). In a limited search, this exact synthesis was not found in the checked literature; whether Omland’s companion full version covers [G: P] ∈ {2, 3} was not inspected.

Open question. Higher-index Clifford quotients [G: P] ≥ 4 at distance d ≥ 3. At d = 2 the bound of Theorem (in the paper) does not extend to all indices: for odd n ≥ 5, Omland’s code Q_(n) = Fix⟨R^(⊗n), X^(⊗n)⟩, R = diag(ω, ω²), is locally equivalent to a code with Clifford checks, with G ≅ S₃, P = {I} and dim Q_(n) = (2^(n − 1) − 1)/3 > K_(P)(n, 2) [cited in the paper]. For d ≥ 3, can a full code with Clifford checks and non-cyclic quotient H = G/P of order |H| ≥ 4 (such as S₃, ℤ₂², or ℤ₃²) satisfy dim 𝒱 > K_(P)(n, d)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| pauli-closure-bounds-single-generator-clifford-reproduction-1.0.0.zip | 156,124 | `d09583f3d6e988e08d0516bb7cd3ea92720fdf4ebc75dc6bd9783fee41de37fc` | [Zenodo](https://zenodo.org/records/25867779/files/pauli-closure-bounds-single-generator-clifford-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_pauli-closure-bounds-single-generator-clifford.pdf](Jung_2026_pauli-closure-bounds-single-generator-clifford.pdf) | 141,071 | `87b3a665b9735dbae65bd237080a11aa86283fb8e163235a0b67e293fbbcb233` | [Zenodo](https://zenodo.org/records/25867779/files/Jung_2026_pauli-closure-bounds-single-generator-clifford.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_product_check_qec.py` (-ISB, -ISBO): `THM3_TRIPLE_COLLAPSE_CASES=142 THM4_SYM_DROP=11`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25867779](https://doi.org/10.5281/zenodo.25867779) |

## Cite

```bibtex
@misc{jung25867778,
  author = {Jung, Henry Chan},
  title = {Pauli Closure Bounds and Single-Generator Clifford Extensions for Product-Check Quantum Codes},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25867779}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

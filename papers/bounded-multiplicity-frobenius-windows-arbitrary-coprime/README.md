# Bounded-Multiplicity Frobenius Windows for Arbitrary Coprime k-Tuples via Apéry-Set Complementation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25624704](https://doi.org/10.5281/zenodo.25624704) · [All versions: 10.5281/zenodo.25624703](https://doi.org/10.5281/zenodo.25624703) · [Zenodo record](https://zenodo.org/records/25624704)

**Keywords:** Frobenius problem, Apery set, bounded multiplicities, bulk surplus peeling, jump-peel, McNugget numbers, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Earlier bounded-multiplicity Frobenius window theorems relied on Chinese Remainder Theorem (CRT) factorization for pairwise-product generators a_(j) = M/p_(j), leaving arbitrary non-product coprime k-tuples open. We remove the product restriction entirely. Let k ≥ 2 and let a₁, …, a_(k) ≥ 2 be any integers with gcd (a₁, …, a_(k)) = 1, generating the numerical semigroup S = ⟨a₁, …, a_(k)⟩. Let Ap(S; a₁) = {w(0), …, w(a₁ − 1)} be the Apéry set with respect to a₁, so that the classical Brauer–Shockley conductor is G = max_(r)w(r) − a₁ + 1. Fix a minimal representation w(r) = ∑_j=2^k c_r,j a_j for each residue class r (necessarily c_(r, 1) = 0), and define the Apéry envelope m_(j) = max_(0 ≤ r < a₁)c_(r, j) and M_env = ∑_j=2^k m_j a_j. For any finite multiset D_0 = _j=1^k [a_j]^n_j with n_(j) ≥ m_(j) (j ≥ 2), surplus capacity S_cap = ∑_j=2^k (n_j - m_j) a_j, and total capacity C_0 = ∑_j=1^k n_j a_j, we prove that if C₀ ≥ max (2G, 2M_(env) − 1) and (whenever S_(cap) > 0) n₁a₁ ≥ G + a_(max)^(sur) − 1 where a_(max)^(sur) = max {a_(j): j ≥ 2, n_(j) > m_(j)}, then {G, G + 1, …, C₀ − G} ⊆ 𝒮₀. Once the Apéry table is precomputed, a bounded witness for any x ∈ [G, C₀ − G] is produced in O(k) arithmetic operations via bulk surplus peeling, a single Apéry lookup, and exact complementation Φ(i) = n − i. As a corollary, multi-slot full-suffix jump-peel achieves zero gap in O(k) time for arbitrary coprime slot weights. We also prove exact sharpness: G − 1 ∉ 𝒮₀ always, and lowering any n_(j) below c_(r, j) for a uniquely represented Apéry element w(r) ∈ [G, C₀ − G] deletes w(r) from 𝒮₀. A pure-integer dual-mode verifier checks 22 assertions across k ∈ {2, 3, 4, 5}—including the McNugget triple (6, 9, 20), the quadruple (6, 10, 15, 17), and the quintuple (6, 10, 14, 15, 21)—covering 390 interior integers and endpoints with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-multiplicity-frobenius-windows-arbitrary-coprime-reproduction-1.0.0.zip | 170,935 | `62fc3bbc87e028129f7a7f398c12f7d08ef9cdad7c239f2b965db2fec5ce7b7c` | [Zenodo](https://zenodo.org/records/25624704/files/bounded-multiplicity-frobenius-windows-arbitrary-coprime-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_bounded-multiplicity-frobenius-windows-arbitrary-coprime.pdf](Jung_2026_bounded-multiplicity-frobenius-windows-arbitrary-coprime.pdf) | 163,387 | `4478eb99db41de4951f45e5dc07086221e45af71ac448e2cc008698c3ae2ef48` | [Zenodo](https://zenodo.org/records/25624704/files/Jung_2026_bounded-multiplicity-frobenius-windows-arbitrary-coprime.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq32.py` (-ISB, -ISBO): `SUMMARY PASSED=22 FAILED=0 FROB_CASES=9 WIN_INTS=390 JP_ZERO_GAP=6 SHARP_HOLES=7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624704](https://doi.org/10.5281/zenodo.25624704) |

## Cite

```bibtex
@misc{jung25624703,
  author = {Jung, Henry Chan},
  title = {Bounded-Multiplicity Frobenius Windows for Arbitrary Coprime k-Tuples via Apéry-Set Complementation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25624704}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

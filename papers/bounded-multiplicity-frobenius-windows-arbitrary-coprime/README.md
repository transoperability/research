# Bounded-Multiplicity Frobenius Windows for Arbitrary Coprime k-Tuples via Apéry-Set Complementation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25748140](https://doi.org/10.5281/zenodo.25748140) · [All versions: 10.5281/zenodo.25624703](https://doi.org/10.5281/zenodo.25624703) · [Zenodo record](https://zenodo.org/records/25748140)

**Keywords:** Frobenius problem, Apery set, bounded multiplicities, bulk surplus peeling, jump-peel, McNugget numbers, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Earlier bounded-multiplicity Frobenius window theorems relied on Chinese Remainder Theorem (CRT) factorization for pairwise-product generators a_(j) = M/p_(j), leaving arbitrary non-product coprime k-tuples open. We remove the product restriction entirely. Let k ≥ 2 and let a₁, …, a_(k) ≥ 2 be any integers with gcd (a₁, …, a_(k)) = 1, generating the numerical semigroup S = ⟨a₁, …, a_(k)⟩. Let Ap(S; a₁) = {w(0), …, w(a₁ − 1)} be the Apéry set with respect to a₁, so that the classical Brauer–Shockley conductor is G = max_(r)w(r) − a₁ + 1. Fix a minimal representation w(r) = ∑_j=2^k c_r,j a_j for each residue class r (necessarily c_(r, 1) = 0), and define the Apéry envelope m_(j) = max_(0 ≤ r < a₁)c_(r, j) and M_env = ∑_j=2^k m_j a_j. For any finite multiset D_0 = _j=1^k [a_j]^n_j with n_(j) ≥ m_(j) (j ≥ 2), surplus capacity S_cap = ∑_j=2^k (n_j - m_j) a_j, and total capacity C_0 = ∑_j=1^k n_j a_j, we prove that if C₀ ≥ max (2G, 2M_(env) − 1) and (whenever S_(cap) > 0) n₁a₁ ≥ G + a_(max)^(sur) − 1 where a_(max)^(sur) = max {a_(j): j ≥ 2, n_(j) > m_(j)}, then {G, G + 1, …, C₀ − G} ⊆ 𝒮₀. Once the Apéry table is precomputed, a bounded witness for any x ∈ [G, C₀ − G] is produced in O(k) arithmetic operations via bulk surplus peeling, a single Apéry lookup, and exact complementation Φ(i) = n − i. As a corollary, once a suffix load A is realized within ℱ_(r)(k) (at most one pivot in S₁) and d₀^(req) = m_(r) − A ∈ [G, C₀ − G], multi-slot full-suffix jump-peel achieves zero gap with an O(k) outer-ring construction (unit-cost arithmetic, Apéry table precomputed) for arbitrary coprime slot weights. We also prove two sharpness statements: G − 1 ∉ 𝒮₀ always (and by complementation C₀ − G + 1 ∉ 𝒮₀, so the window is a maximal contiguous interval), and lowering any n_(j) below c_(r, j) for a uniquely represented Apéry element w(r) ∈ [G, C₀ − G] deletes w(r) from 𝒮₀. A pure-integer dual-mode verifier checks 22 assertions across k ∈ {2, 3, 4, 5}—including the McNugget triple (6, 9, 20), the quadruple (6, 10, 15, 17), and the quintuple (6, 10, 14, 15, 21)—covering 387 exhaustive interior integers and 3 sampled points (lo/mid/hi) with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-multiplicity-frobenius-windows-arbitrary-coprime-reproduction-1.0.1.zip |  | `aa43a4ce5eb1b3895ee3a0ab727683f9439f980a26906cbeee2dd372f11931f4` | [Zenodo](https://zenodo.org/records/25748140/files/bounded-multiplicity-frobenius-windows-arbitrary-coprime-reproduction-1.0.1.zip?download=1) |
| Jung_2026_bounded-multiplicity-frobenius-windows-arbitrary-coprime.pdf |  | `483f1e21aa996289a009cad0ff4e1580ba07e0a20f8ddb16030bdffa9fefa24a` | [Zenodo](https://zenodo.org/records/25748140/files/Jung_2026_bounded-multiplicity-frobenius-windows-arbitrary-coprime.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_apery_windows.py` (-ISB, -ISBO): `SUMMARY PASSED=22 FAILED=0 FROB_CASES=9 WIN_INTS=390 JP_ZERO_GAP=6 SHARP_HOLES=7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25748140](https://doi.org/10.5281/zenodo.25748140) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624704](https://doi.org/10.5281/zenodo.25624704) |

## Cite

```bibtex
@misc{jung25624703,
  author = {Jung, Henry Chan},
  title = {Bounded-Multiplicity Frobenius Windows for Arbitrary Coprime k-Tuples via Apéry-Set Complementation},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25748140}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

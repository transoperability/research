# Prime-Size Spectral-to-Tiling Dichotomy and Exact Threshold at Seven

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25837498](https://doi.org/10.5281/zenodo.25837498) · [All versions: 10.5281/zenodo.25819986](https://doi.org/10.5281/zenodo.25819986) · [Zenodo record](https://zenodo.org/records/25837498)

**Keywords:** spectral sets, Fuglede conjecture, finite Abelian groups, Butson Hadamard matrices, cyclotomic fields, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Weiqi Zhou’s cyclotomic quotient isomorphism ℤ[ζ_(mp^(k))]/⟨1 − ζ_(p^(k))⟩ ≅ ℤ[ζ_(m)]/⟨p⟩ (arXiv:2612.40943v1, mirror aiXiv:2612.10690), which proved that every spectral set of smallest-prime-divisor size in a finite Abelian group G tiles G (extending Kolountzakis–Matolcsi’s 2006 result for all sizes |A| ≤ 5), we establish a universal prime-size spectral-to-tiling dichotomy and pinpoint the exact threshold at p = 7. First, we give a reduction-independent short Galois-norm collapse proof that removes the odd-m restriction and holds for all cardinalities L ≥ 1 and all moduli m ≥ 1 (even or odd). Second, we prove that for every finite Abelian group G = G_(m) × G_(p) and every prime p, a spectral pair (A, S) of size p either forces p ∣ |G| and tiles G, or projects injectively onto a coprime spectral pair realizing a Butson Hadamard matrix in BH (p, M(G_(m))) with p ∤ M(G_(m)). Third, we derive two exclusion criteria beyond smallest prime divisors: Criterion A (via Lam–Leung’s semigroup theorem): if p is not a nonnegative integer combination of the primes q < p dividing |G|, then every spectral set of size p tiles G when p ∣ |G|, and no spectral set of size p exists when p ∤ |G|; in particular, when |G| has at least two distinct prime divisors, every spectral set of the second-smallest prime divisor size p₂ tiles G; and Criterion B (via self-conjugate prime ideals), covering infinite families (p = 5, M(G_(m)) ∣ 2 ⋅ 3^(b)) and (p = 7, M(G_(m)) ∣ 2 ⋅ 5^(b)). Finally, building on Petrescu’s (1997) existence of BH (7, 6), we present an explicit certified exponent matrix E ∈ M₇(ℤ₆), its spectral embedding in ℤ₆⁶, and its non-tiling lift into ℤ₆⁶ × ℤ₇ (order 326,592, divisible by 7). The finite illustrations and the explicit BH (7, 6) verification are reproduced by a standalone pure-Python verifier with zero external dependencies (the universal theorems rest on the proofs).

Open question. What is the minimum rank d for which ℤ₆^(d) × ℤ₇ admits a spectral set of size 7 that does not tile it (the construction above gives d ≤ 6), and can any prime-size spectral set fail to tile a cyclic group ℤ_(n) whose order has at least three distinct prime divisors? (For ℤ_(p^(a)q^(b)), spectral sets always tile by Song–Wang [cited in the paper].)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_prime-size-spectral-tiling-dichotomy-exact.pdf |  | `55c30dce63d152be28551ec849267f047dbe35ce4c5526e1dcd6701d2034c00e` | [Zenodo](https://zenodo.org/records/25837498/files/Jung_2026_prime-size-spectral-tiling-dichotomy-exact.pdf?download=1) |
| prime-size-spectral-tiling-dichotomy-exact-reproduction-1.0.2.zip |  | `c38ce4c620d0e749b438e66c0de2c03cba4d04c5a16b94ee1a40ab54d146988c` | [Zenodo](https://zenodo.org/records/25837498/files/prime-size-spectral-tiling-dichotomy-exact-reproduction-1.0.2.zip?download=1) |

## Machine check before release

- `verify_prime_spectral.py` (-ISB, -ISBO): `VERIFIER_STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25837498](https://doi.org/10.5281/zenodo.25837498) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25831031](https://doi.org/10.5281/zenodo.25831031) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25819987](https://doi.org/10.5281/zenodo.25819987) |

## Cite

```bibtex
@misc{jung25819986,
  author = {Jung, Henry Chan},
  title = {Prime-Size Spectral-to-Tiling Dichotomy and Exact Threshold at Seven},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25837498}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

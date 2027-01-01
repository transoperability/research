# Bounded-Multiplicity Three-Generator Frobenius Windows for Pairwise-Scaled Triples and O(1) Zero-Gap Attainment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25786292](https://doi.org/10.5281/zenodo.25786292) · [All versions: 10.5281/zenodo.25624641](https://doi.org/10.5281/zenodo.25624641) · [Zenodo record](https://zenodo.org/records/25786292)

**Keywords:** Frobenius problem, Chinese Remainder Theorem, bounded multiplicities, subset sum, jump-peel, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Two-generator bounded-multiplicity Frobenius windows certify O(1) zero-gap attainment in multi-slot full-suffix jump-peel whenever the first slot D₀ contains a coprime pair with sufficient multiplicities. When no pair of block sizes in D₀ is coprime, however, every pairwise reduction collapses. We resolve this three-generator frontier for the canonical pairwise-scaled family (a, b, c) = (pq, pr, qr) with pairwise coprime integers p, q, r ≥ 2, whose global gcd is 1 while every pairwise gcd is strictly greater than 1. Let G = 2pqr − pq − pr − qr + 1 be the classical unbounded conductor (the Frobenius number f(pq, pr, qr) = 2pqr − pq − pr − qr for pairwise coprime p, q, r is classical via Apéry sets; see e.g. and the discussion of free numerical semigroups), D₀ = [a]^(n_(a)) ⊔ [b]^(n_(b)) ⊔ [c]^(n_(c)), and C₀ = n_(a)a + n_(b)b + n_(c)c. We prove that if n_(a) ≥ r − 1, n_(b) ≥ q − 1, n_(c) ≥ p − 1, and the window-nonemptiness condition C₀ ≥ 2G holds, then every integer x ∈ {G, G + 1, …, C₀ − G} lies in the bounded subset-sum set 𝒮₀, with an explicit O(1) constructive witness (unit-cost arithmetic) obtained by Chinese Remainder Theorem (CRT) lifting and greedy quotient packing. Complementation symmetry x ↦ C₀ − x makes the upper-bound proof identical to the lower-bound proof. Conditioned on a suffix realization of load A with target m_(r) (Remark), whenever the residual demand d₀^(req) = m_(r) − A falls in [G, C₀ − G], realizes d₀^(req) exactly inside D₀ in O(1) unit-cost arithmetic operations with no remainder pivot in D₀. We prove exact sharpness: G − 1 ∉ 𝒮₀ always, and lowering n_(a) to r − 2 creates unrepresentable canonical holes inside [G, C₀ − G] whenever the window is nonempty and long enough (e.g. C₀ ≥ 2G + r − 1; witnessed on (6, 10, 15), (6, 14, 21), (10, 14, 35), and (12, 15, 20), while minimal counts such as (3, 2, 1) for (2, 3, 5) yield an empty window C₀ = 53 < 60 = 2G). Finally, we prove that the identical CRT argument generalizes to any k ≥ 2 pairwise coprime factors p₁, …, p_(k) with generators a_(j) = M/p_(j) (M = ∏_(ℓ)p_(ℓ)) and conductor G_k = (k-1)M - ∑_j=1^k a_j + 1, giving O(k) constructive packing and matching sharpness. A pure-integer dual-mode verifier checks 24 assertions (Theorems 1–3, sharpness, zero-gap witnesses, and k = 4 cases) across 79 triple-window integers and 36 quadruple-window integers with zero failures; Corollary 1 is proved in the text and is not part of the 24 verifier assertions.

Open question. Non-scaled coprime triples and Apéry usage profile. For an arbitrary coprime triple (a, b, c), each Apéry element w_(ρ) ∈ Ap(S; a) (S = ⟨a, b, c⟩) has representations w_(ρ) = jb + kc; let u_(a)(ρ) be the minimum of max (j, k) over such representations and E_(*)(a, b, c):= max_(ρ)u_(a)(ρ) (e.g. E_(*)(6, 10, 15) = 2, E_(*)(4, 7, 9) = 2, E_(*)(6, 14, 21) = 2, E_(*)(5, 7, 11) = 2, and E_(*)(8, 9, 15) = 4). Note max Ap(S; a) = G + a − 1 identically (Selmer), so the usage profile, not the Apéry …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-multiplicity-three-generator-frobenius-windows-reproduction-1.0.3.zip |  | `7efb6fa498d345d1fab261aef199dd2dae43f06c9c45e5ed90d920a8a794ea20` | [Zenodo](https://zenodo.org/records/25786292/files/bounded-multiplicity-three-generator-frobenius-windows-reproduction-1.0.3.zip?download=1) |
| Jung_2026_bounded-multiplicity-three-generator-frobenius-windows.pdf |  | `a4ac1acee91ff7b30eb327caf41246c69c9e14e30c1986394074f606ed490c27` | [Zenodo](https://zenodo.org/records/25786292/files/Jung_2026_bounded-multiplicity-three-generator-frobenius-windows.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_crt_windows.py` (-ISB, -ISBO): `SUMMARY PASSED=24 FAILED=0 FROB_TRIPLES=9 WIN_INTS=79 JP_ZERO_GAP=6 SHARP_HOLES=6 K4_CHECKS=2 K4_WIN_INTS=36`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25786292](https://doi.org/10.5281/zenodo.25786292) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25773884](https://doi.org/10.5281/zenodo.25773884) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25668803](https://doi.org/10.5281/zenodo.25668803) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624642](https://doi.org/10.5281/zenodo.25624642) |

## Cite

```bibtex
@misc{jung25624641,
  author = {Jung, Henry Chan},
  title = {Bounded-Multiplicity Three-Generator Frobenius Windows for Pairwise-Scaled Triples and O(1) Zero-Gap Attainment},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25786292}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

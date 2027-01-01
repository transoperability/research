# Inter-Zero Collision Cliffs, Complementary Parity Offset, and Third-Cycle Countdown on T = S + eN

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25822574](https://doi.org/10.5281/zenodo.25822574) · [All versions: 10.5281/zenodo.25474733](https://doi.org/10.5281/zenodo.25474733) · [Zenodo record](https://zenodo.org/records/25822574)

**Keywords:** numerical semigroups, Apery set, canonical trace ideal, inter-zero collision cliff, complementary parity offset, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

We certify three exact finite-range laws for the canonical-trace deficit Δ(T) = ∑_r=0^e-1 ⌊ (c_r - t_r)/e ⌋ of the enlarged numerical semigroup T_(w_(L), m, p_(L)) = S_(w_(L), m, p_(L)) + eℕ = ⟨e, x − w_(L), …, x⟩ (d = 2 + w_(L)m, x = p_(L)d + 2, e = x − d), where S_(w_(L), m, p_(L)) = ⟨x − w_(L), …, x⟩ has multiplicity x − w_(L) > e. A standalone pure-integer verifier certifies 152/152 checks (0/152 passing under --negative, exit code 2 on unknown flags). First, for w_(L) ∈ {11, 12, 13, 14}, r ∈ {1, 2}, and p_(L) ∈ {6, 7}, the unified zero-lattice formula with s(w_(L)) = gcd (w_(L), 2) yields Δ(T) = 0, bdiff(1) = σ(k, p_(L)), exit drop bdiff(p_(L)) = (2k − 5)p_(L) + 2, and recovery bdiff(p_(L) + 1) = σ(k − 2, p_(L)). Second, for (w_(L), k) ∈ {(8, 13), (10, 11)} and p_(L) ∈ {6, 7, 8, 9}, a recursive third countdown cycle starts after the second exit at j = 2p_(L) − 1 (where bdiff = σ(k − 3, p_(L))), with L₂(p_(L)) steps of slope σ(k − 4, p_(L)), an odd-p_(L) midpoint σ(k − 3, p_(L)), L₂(p_(L)) steps of slope σ(k − 2, p_(L)), third exit σ(k − 5, p_(L)), and recovery σ(k − 6, p_(L)). Third, on w_(L) = 6 (r = 3, m^((6, 3)) = 10p_(L) − 6) across p_(L) ∈ {6, 7, 8, 9, 10}, the third cycle collides with m^((6, 2)) = 7p_(L) − 4 at j_(hit) = 3p_(L) − 2, producing the complementary parity offset bdiff(j_(off)) = σ(6, p_(L)) + π̄(p_(L))p_(L) with π̄(p_(L)) = 3 − 2(p_(L) mod 2) and the quadratic cliff Δ(T_(6, m^((6, 2)) + 1, p_(L))) = 42p_(L)² − 37p_(L) − 6. We also record a separate post-release check unifying the cliff formula across w_(L) ∈ {6, …, 14}, r ∈ {0, 1, 2, 3}, p_(L) ∈ {6, …, 12} and extending Theorems 1–3 numerically up to w_(L) ≤ 18 and p_(L) ≤ 14.

Open question. Prove the unified cliff formula above, the (w_(L), r) = (8, 2) collision law, and Theorems (in the paper)– (in the paper) for all w_(L) ≥ 6, r ≥ 1, and p_(L) ≥ 6.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| inter-zero-collision-cliffs-complementary-parity-reproduction-1.0.1.zip |  | `e6e0c759ed8ffa2f24a03a2237b254eec5db13bd49c6b1d79adcde2046c68ff4` | [Zenodo](https://zenodo.org/records/25822574/files/inter-zero-collision-cliffs-complementary-parity-reproduction-1.0.1.zip?download=1) |
| Jung_2026_inter-zero-collision-cliffs-complementary-parity.pdf |  | `d19aa820c5d9cb2a4aa84e5094235a965b7f62a129256a3b8b8f6ef43767a505` | [Zenodo](https://zenodo.org/records/25822574/files/Jung_2026_inter-zero-collision-cliffs-complementary-parity.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq105.py` (-ISB, -ISBO): `TOTAL: 152/152 passing checks`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25822574](https://doi.org/10.5281/zenodo.25822574) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25474734](https://doi.org/10.5281/zenodo.25474734) |

## Cite

```bibtex
@misc{jung25474733,
  author = {Jung, Henry Chan},
  title = {Inter-Zero Collision Cliffs, Complementary Parity Offset, and Third-Cycle Countdown on T = S + eN},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25822574}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

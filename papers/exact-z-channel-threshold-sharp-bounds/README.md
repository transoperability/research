# Exact Z-Channel Threshold and Sharp Bounds for Polynomial Decoders over Finite Fields

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25816845](https://doi.org/10.5281/zenodo.25816845) · [All versions: 10.5281/zenodo.25814795](https://doi.org/10.5281/zenodo.25814795) · [Zenodo record](https://zenodo.org/records/25816845)

**Keywords:** polynomial decoders, finite fields, Z-channel, Birkhoff majorization, binary symmetric channel, shared-hub generating function, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Lu, He, and Tang (Exponential Decay of Block Success for Polynomial Decoders over Finite Fields, arXiv:2612.37062v1) prove finite-length product and joint-cost upper bounds on the block success probability of polynomial decoders over q-ary symmetric channels, extend them to full-support memoryless channels via the minimum transition entry δ = min_(x, y)W(y ∣ x) > 0, and leave open the exact leading constant for binary majority decoding and multi-output shared-hub behavior. We resolve four exact boundaries around those results. First, over the asymmetric binary Z-channel Z(p) with p ∈ (0, 1/2], the exact maximum success probability for arbitrary blocklength n ≥ 1, arbitrary deterministic encoder, and ordered decoder degrees 0 ≤ d₁ ≤ … ≤ d_(k) is 1-∑_j=1^k 2^-jp^d_j, showing that full support (δ > 0) is sharply necessary and that p = 1/2 is a sharp threshold. Second, replacing δ by the largest parameter s_(maj)(W) whose geometric profile majorizes every sorted channel row strengthens the memoryless-channel extension uniformly, with certified ratio s_(maj)/s_(P9) → ∞ along an explicit ternary family. Third, for degree-2 Boolean decoders over BSC(p), three-bit majority uniquely attains (1 − p)²(1 + 2p) among all rank-1 quadratics for every p ∈ (0, 1/2), and every degree-2 decoder of arbitrary rank satisfies 1 − P_(succ) ≥ 3p² − O(p³) (or ≥ p/2 − O(p²)) as p → 0⁺. Fourth, for k balanced quadratic outputs sharing one hub variable over 𝔽_(q), we compute exact cost generating functions for q ∈ {2, 3} and prove asymptotic affine-rate collapse whenever the number of shared hubs satisfies h = o(k). All finite exact-rational witnesses are reproduced by a standalone standard-library Python verifier.

Open question. (1) Does every degree-2 Boolean decoder of arbitrary rank r ≥ 2 and arbitrary n ≥ 1 satisfy P_(succ)^(BSC(p))(E, f) ≤ (1 − p)²(1 + 2p) for all p ∈ (0, 1/2)? (2) For D = 2^(r) ≥ 4, does every degree-D Boolean decoder with 1 − P_(succ) = O(p^(D)) satisfy 1-P_succ(2D-1,D)p^D-O(p^D+1), or can a non-symmetric degree-4 polynomial achieve a strictly smaller leading constant than C(7, 4) = 35? (3) Determine the exact optimum of P_(succ)^(Z(p))(E, f) for p ∈ (1/2, 1). Start here. Run python3 -I -B verify_poly_decoders.py from the archive root to reproduce every witness in Table (in the paper), then examine the 37 Eulerian odd-edge graphs on n ≤ 5 vertices (minimum error 27/32 at p = 1/4).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-z-channel-threshold-sharp-bounds-reproduction-1.0.1.zip |  | `5771d2abffcf65b5f0034c9412495ebf5f8cdae328b85811c2d9c2789764aa97` | [Zenodo](https://zenodo.org/records/25816845/files/exact-z-channel-threshold-sharp-bounds-reproduction-1.0.1.zip?download=1) |
| Jung_2026_exact-z-channel-threshold-sharp-bounds.pdf |  | `704765c4030f3ac95308841cb43e4f005ec22ba43693d71fdcedeff910b9016e` | [Zenodo](https://zenodo.org/records/25816845/files/Jung_2026_exact-z-channel-threshold-sharp-bounds.pdf?download=1) |

## Machine check before release

- `verify_poly_decoders.py` (-ISB, -ISBO): `POLY_DECODERS_VERIFICATION_STATUS PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25816845](https://doi.org/10.5281/zenodo.25816845) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25814796](https://doi.org/10.5281/zenodo.25814796) |

## Cite

```bibtex
@misc{jung25814795,
  author = {Jung, Henry Chan},
  title = {Exact Z-Channel Threshold and Sharp Bounds for Polynomial Decoders over Finite Fields},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25816845}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

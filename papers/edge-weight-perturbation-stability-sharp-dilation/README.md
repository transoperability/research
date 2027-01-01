# Edge-Weight Perturbation Stability and Sharp Dilation Tightness in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-28 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25699439](https://doi.org/10.5281/zenodo.25699439) · [All versions: 10.5281/zenodo.25653043](https://doi.org/10.5281/zenodo.25653043) · [Zenodo record](https://zenodo.org/records/25699439)

**Keywords:** weighted graph burning, edge-weight perturbation, dilation stability, re-anchoring budget, Galois horizon dual, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In re-anchored weighted graph burning, the re-anchoring budget q_(G, 𝒜)^(*)(k) and Galois horizon dual k_(G, 𝒜)^(*)(q) measure how closely a fixed spine–schedule pair 𝒜 = (U, π) tracks a valid burning schedule on a connected graph G = (V, E, w). We study how these quantities respond when positive integer edge weights are perturbed from w to w̃ on the same graph (V, E). We prove: (i) Monotonicity and Multiplicative Dilation Stability—if w̃(e) ≤ λw(e) for all e ∈ E (λ ∈ ℤ_(≥ 1)), then b_(w)(G̃) ≤ λ(b_(w)(G) − 1) + 1, q_(G̃, 𝒜)^(*)(λk + (λ − 1)(c_(r) − 1)) ≤ q_(G, 𝒜)^(*)(k), and k_(G̃, 𝒜)^(*)(q) ≤ λ k_(G, 𝒜)^(*)(q) + (λ − 1)(c_(r) − 1) for all k, q ≥ 0, combining with pointwise multiset–Hamming distance into a joint spine–weight perturbation bound; (ii) Exact Tightness and Unit-Step Sensitivity—the burning dilation bound is attained on the star S_(λ + 1), the horizon dilation bound is attained for every λ ≥ 1, c_(r) ≥ 1, and W ≥ c_(r) − 1 on P_(W + 1) (w ≡ 1, w̃ ≡ λ), where a unit-step increase (λ = 2) shifts k^(*)(0) by W, for budget q = 1 the exact threshold W ≤ 2⌊(L − 1)/λ⌋ + ⌊(L − 2)/λ⌋ + 1 yields a linear jump (λ − 1)W/3 + O(1), and more generally for every fixed q ≥ 0 and L > q the exact capacity threshold W+1≤⌊(L-q-1)/λ⌋+1+∑_i=1^q(2⌊(L-i)/λ⌋+1) yields a linear jump (λ − 1)W/(2q + 1) + O_(q, λ, c_(r))(1); and (iii) Uniform Scaling on Complete Graphs and Stars—specializing to w̃ = λw yields b_(w)(G^((λ))) ≤ |V| and exact eccentricity-based k^(*)(0) formulas on K_(n)^((λ)) and K_(1, m)^((λ)) (handling m = 1 separately). Pure-integer dual-solver verification confirms all bounds on 5 graph pairs (including 9 Area monotonicity and 13 joint k^(*) checks), 50 random dilation pairs (distance, b_(w) dilation, and b_(w) ≤ |V|), 12 extremal q = 0 instances, 6 exact q = 1 path instances, 2592 fixed-q capacity tuples (plus W ∈ {300,900} examples), and 35 uniform-scaling complete-graph and star instances (m ∈ {1..5}).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_edge-weight-perturbation-stability-sharp-dilation.pdf |  | `9eeadec45c7004e89688e41d38c15e1cf2b5261b0ed385ed0afd23b7459ba421` | [Zenodo](https://zenodo.org/records/25699439/files/Jung_2026_edge-weight-perturbation-stability-sharp-dilation.pdf?download=1) |
| edge-weight-perturbation-stability-sharp-dilation-reproduction-1.0.3.zip |  | `1b55cf02f0df3ac3362e0cfcbb2b4328929a439e45b0fc2e12cc782a1c94d380` | [Zenodo](https://zenodo.org/records/25699439/files/edge-weight-perturbation-stability-sharp-dilation-reproduction-1.0.3.zip?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25699439](https://doi.org/10.5281/zenodo.25699439) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25693722](https://doi.org/10.5281/zenodo.25693722) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25673494](https://doi.org/10.5281/zenodo.25673494) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25653044](https://doi.org/10.5281/zenodo.25653044) |

## Cite

```bibtex
@misc{jung25653043,
  author = {Jung, Henry Chan},
  title = {Edge-Weight Perturbation Stability and Sharp Dilation Tightness in Weighted Graph Burning},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25699439}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

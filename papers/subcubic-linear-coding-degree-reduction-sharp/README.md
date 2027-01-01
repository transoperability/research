# Subcubic Linear-Coding Degree Reduction and Sharp Degree-Threshold Dichotomy for Multiple-Unicast Networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25820555](https://doi.org/10.5281/zenodo.25820555) · [All versions: 10.5281/zenodo.25820554](https://doi.org/10.5281/zenodo.25820554) · [Zenodo record](https://zenodo.org/records/25820555)

**Keywords:** network coding, multiple-unicast, degree reduction, subcubic graphs, modular pipelining, degree threshold dichotomy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the model of finite connected simple undirected unit-capacity multiple-unicast networks with k ≥ 1 ordered pairs (s_(i), t_(i)) (s_(i) ≠ t_(i)), Charles Cao (arXiv:2612.40124v1) proved a Θ(log k) worst-case gap between linear network coding over 𝔽₄₀₉₆ and fractional multicommodity routing, leaving open whether the same logarithmic advantage holds when maximum degree is bounded independently of k. We resolve this question affirmatively at the smallest possible degree Δ = 3. Using an explicit subcubic crossbar gadget H_(D) (2D² + D vertices, 3D² internal edges, maximum degree 3) together with modular interleaved pipelining at global stride S = 2Δ_(port)(G) + 2, we preserve the exact linear coding capacity C_(lin)(I^(′); F) = C_(lin)(I; F) over every finite field F while satisfying R_(flow)(I^(′)) ≤ R_(flow)(I). Consequently, ρ_(lin, F)^((Δ))(k) = ρ_(lin, F)(k) for every Δ ≥ 3, k ≥ 1, and finite field F; applying the reduction to Cao’s instances gives subcubic instances with the exact same 2k distinct leaf terminals, C_(lin)(I_(k)^(′); 𝔽₄₀₉₆) = C_(code)(I_(k)^(′)) = 1, and ρ_(lin, 4096)⁽³⁾(k) = Θ(log k). Conversely, every connected simple network with Δ ≤ 2 is a path or cycle, where Okamura–Seymour (1981) enforces ρ⁽²⁾(k) = 1. Thus Δ = 3 is the exact degree threshold separating zero advantage from the full logarithmic gap.

Open question. (1) Does every finite connected simple unit-capacity multiple-unicast instance admit a subcubic (Δ ≤ 3) unit-capacity instance with the same k sessions preserving the non-linear coding capacity C_(code)(I^(′)) = C_(code)(I) (or up to a constant factor)? (2) Can a degree-D hub in a linear network code be simulated at rate 1 by a simple subcubic unit-capacity gadget of size o(D²) (e.g. O(Dlog D))?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_subcubic-linear-coding-degree-reduction-sharp.pdf |  | `1b1b777a929d3ccd28ee812dbe8013a4891d94332cb21e532e2e52c2beb23ff6` | [Zenodo](https://zenodo.org/records/25820555/files/Jung_2026_subcubic-linear-coding-degree-reduction-sharp.pdf?download=1) |
| subcubic-linear-coding-degree-reduction-sharp-reproduction-1.0.0.zip |  | `2799d97fe99321d7c3cd78bfb2d9d51cc3c31bb4662d80501ae5ba33238fd916` | [Zenodo](https://zenodo.org/records/25820555/files/subcubic-linear-coding-degree-reduction-sharp-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_subcubic_network_coding.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820555](https://doi.org/10.5281/zenodo.25820555) |

## Cite

```bibtex
@misc{jung25820554,
  author = {Jung, Henry Chan},
  title = {Subcubic Linear-Coding Degree Reduction and Sharp Degree-Threshold Dichotomy for Multiple-Unicast Networks},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820555}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

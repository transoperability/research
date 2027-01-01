# Exponential LFSR Periods, Sharp Termination Depths, and the Exact Dynamical Spectrum of Iterated Asymmetric-Kernel Non-Contingency

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25638286](https://doi.org/10.5281/zenodo.25638286) · [All versions: 10.5281/zenodo.25638285](https://doi.org/10.5281/zenodo.25638285) · [Zenodo record](https://zenodo.org/records/25638286)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, non-contingency logic, asymmetric kernel, oriented graphs, linear feedback shift registers

## Abstract

Iterating the asymmetric-kernel non-contingency operator Δ^(≻) on a finite Kripke frame (W, R) defines a discrete dynamical system D: 2^(W) → 2^(W) governed solely by the oriented graph A = R^(≻) = R R⁻¹. Whereas prior studies settled the depth-1/2 Boolean atlas of {Δ^(≻)p, Δ^(≻,2)p, Δ^(≻)p → Δ^(≻,2)p, Δ^(≻,2)p → Δ^(≻)p}, the arbitrary-depth dynamics of Δ^(≻,k)p (k ≥ 1) exhibit unexpected algebraic richness. First, we prove that every acyclic oriented graph on n ≥ 2 vertices terminates in finite depth τ(A) ≤ n − 1, achieved sharply for every n ≥ 3 by the transitive tournament T_(n) (separating Δ^(≻,n − 1)p from Δ^(≻,n − 2)p). Second, we determine the exact threshold for eternal oscillation: every oriented graph with |W| ≤ 3 terminates in depth at most 2, while at |W| = 4 the sink-coned 3-cycle Ĉ₃ is the unique non-terminating oriented graph up to isomorphism (8 labeled oriented graphs, 128 labeled Kripke frames, exact period 3). Third, we establish an exact 𝔽₂-linear conjugacy on out-degree-2 fork structures: passing to complemented state vectors y_(k) = 1 + D_(k)(V) ∈ 𝔽₂^(W) turns D into a linear map over 𝔽₂. From this we construct, for every primitive trinomial x^(m) + x^(a) + 1 ∈ 𝔽₂[x] with 1 ≤ a ≤ m − 3, an (m + 1)-vertex oriented graph G_(m, a) whose Δ^(≻)-dynamics is an exact maximal-length linear feedback shift register (LFSR) of exponential period 2^(m) − 1 = 2^(|W|−1) − 1 (realizing periods 15, 31, 63,127 on |W| = 5, 6, 7, 8), and show that on the 5-vertex regular cyclic tournament C₅^((1, 2)), D is conjugate to multiplication by the primitive element T(1 + T) ∈ 𝔽₁₆^(×), collapsing all 30 non-constant valuations 2-to-1 onto a single unique period-15 limit cycle. Finally, we certify the complete dynamical spectrum across all 59,809 labeled oriented graphs on |W| ≤ 5, including the sharp threshold |W| = 5 (480 graphs) for fixed-point-only non-termination.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exponential-lfsr-periods-sharp-termination-depths-reproduction-1.0.0.zip | 129,785 | `4278261d05e89a82ea14dd91936bbf7c288533be68d9a5df49a61b74f9d351af` | [Zenodo](https://zenodo.org/records/25638286/files/exponential-lfsr-periods-sharp-termination-depths-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exponential-lfsr-periods-sharp-termination-depths.pdf](Jung_2026_exponential-lfsr-periods-sharp-termination-depths.pdf) | 119,910 | `679c8758757f117dfb54afbc68726dacb046d5a1ae0f7cf413e91f0daf6ccaa5` | [Zenodo](https://zenodo.org/records/25638286/files/Jung_2026_exponential-lfsr-periods-sharp-termination-depths.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_iterated_dynamics.py` (-ISB, -ISBO): `ITERATED_DYNAMICS_PASS ast_exact_int={'float_lit': 0, 'float_call': 0, 'assert': 0, 'div': 0, 'floordiv': 0, 'eval_exec'`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25638286](https://doi.org/10.5281/zenodo.25638286) |

## Cite

```bibtex
@misc{jung25638285,
  author = {Jung, Henry Chan},
  title = {Exponential LFSR Periods, Sharp Termination Depths, and the Exact Dynamical Spectrum of Iterated Asymmetric-Kernel Non-Contingency},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25638286}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

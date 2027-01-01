# How far one entropy inequality reaches: CSS codes and the hashing rate of the depolarizing channel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25724301](https://doi.org/10.5281/zenodo.25724301) · [All versions: 10.5281/zenodo.25546797](https://doi.org/10.5281/zenodo.25546797) · [Zenodo record](https://zenodo.org/records/25724301)

**Keywords:** depolarizing channel, CSS codes, stabilizer codes, hashing bound, classical duality, Bhattacharyya inequality, erasure channel, Walsh-Hadamard inequality, B2AGI, Transoperability, Theory of Transoperability, ToT, Walsh--Hadamard inequality

## Abstract

Does the quantum capacity of the qubit depolarizing channel 𝒟_(q) equal the hashing rate 1 − H₄(q) at low total error probability q? Recent work by Lyu and He (arXiv:2612.20408v1, 13 December 2026) already proves that the capacity equals the hashing rate for both CSS and general stabilizer codes whenever q ≤ 0.14639457, strictly strengthening the earlier bounds q_c = (3)/(4)(1-2√(2)-2) ≈ 0.0673652 (CSS) and q_s = (2-√(3))/4 ≈ 0.0669872 (stabilizer) of Khodaiemehr and Feng (arXiv:2612.27233v1). The general conjecture for arbitrary entangled inputs remains open. Here we determine how far the binary classical-duality route of Khodaiemehr and Feng reaches. First (), the classical inequality E_(π)(V) ≤ R_(π)(V) fails on repetition codes V = rep_(d) for every π > π_rep = 1-^-1/22 ≈ 0.1069243 (q > q_rep = (3)/(2)π_rep ≈ 0.1603865), where = (1+√(5))/2; at π = 27/250 and d = 200, exact rational interval arithmetic certifies E_(π)(rep₂₀₀)/R_(π)(rep₂₀₀) > 1.2032 even though the trivial bound 2H₂(π) < 1 still holds. Together with this pins the exact classical-duality threshold π_(dual)^(*) = sup {π: E_(π)(V) ≤ R_(π)(V) ∀V} inside [0.0885823, 0.1069243]. Second (), combining the binary linear-code Bhattacharyya entropy inequality of Hassani, Kudekar, Mondelli, and Urbanke (arXiv:2612.21208v1, Theorem 1) with the more-capable comparison BEC(H₂(π)) ≫ BSC(π) and rank–nullity duality gives an alternative proof that no CSS stabilizer code state beats hashing for q ≤ q_CSS = (3)/(2)π_* ≈ 0.1328735, where H_2(π_*) + 2√(π_*(1-π_*)) = 1 (a smaller range than Lyu and He’s 0.14639457). Third (), using the three-bit binary lift of Khodaiemehr and Feng (arXiv:2612.27233v1, proof of Theorem V.13), we establish the exact binary receiver identity D_(B)(S; 𝒟_(q)) = R_(p(q))(L^(*)(S)) and an unconditional erasure receiver lower bound D_(B)(S; 𝒟_(q)) ≥ (ln 2) 𝔼dim (S ∩ M(R^(′))) ≥ H_(QEC(r(q)³))(S) for all stabilizer codes (e.g., at S = ⟨X⟩ and q = 0.09, D_(B) = 0.466180 versus intermediate bound 0.444529 and H_(QEC(r³)) = 0.355989); conditionally on an unproved 4-ary Bhattacharyya conjecture, this yields q ≤ 0.1130910 (also strictly inside Lyu and He’s unconditional 0.14639457). Fourth (), we establish a 4-ary Walsh–Hadamard odd-power inequality on 𝔽₂², and record the exact mass-conservation identity of a coupled 4-ary/1-bit-coset interpolation path (Proposition); turning that path into an entropy comparison is left open (Section 5). Exact rational checks verify the finite numerical bounds, the finite Walsh–Hadamard cases, and the mass-conservation identity; the 4-ary conjecture itself is unproved for every n and q, and no finite check of it is included in this archive.

Open question. First, what is the exact duality threshold π_(dual)^(*) ∈ [0.0885823, 0.1069243]—in particular, do repetition codes attain it (π_(dual)^(*) = π_(rep))? Second, does the coupled 4-ary/1-bit-coset path of Proposition (in the paper) yield a proved Arimoto–Rényi entropy comparison once all output alphabets and the ODE derivative F_(r)^(′)(t) are formally derived? Third, does the unproved 4-ary Bhattacharyya conjecture (in the paper) hold for all additive subgroups S ≤ (𝔽₂²)^(n) and all q ∈ (0, … Start here. For the binary duality threshold π_(dual)^(*), test the repetition-code family and low-density parity-check families inside π ∈ (0.0885823, 0.1069243) by adapting the exact rational entropy evaluator in verify_entropy_reach.py. For the …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| how-far-one-entropy-inequality-reaches-reproduction-1.0.6.zip |  | `0a17a8449ebc0084b3491c915581152dbce27b5cc987cb75d5ded7234de78d4d` | [Zenodo](https://zenodo.org/records/25724301/files/how-far-one-entropy-inequality-reaches-reproduction-1.0.6.zip?download=1) |
| Jung_2026_how-far-one-entropy-inequality-reaches.pdf |  | `b888be8a400941d29f1145206d94ee3c38e0fa61c8e091f49cfd1ec5b86168b8` | [Zenodo](https://zenodo.org/records/25724301/files/Jung_2026_how-far-one-entropy-inequality-reaches.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_entropy_reach.log`, `verify_entropy_reach.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `EntropyReachIdentities.lean`: `'EntropyReachIdentities.simplex7_support_dim_step_monotone' depends on axioms: [propext]`
- `verify_entropy_reach_floatfree.c` (-O0, -O3): `ERASURE_RANK_NULLITY: [7,4] Hamming 128/128 PASS | [[5,1,3]] non-CSS 32/32 PASS`
- `small_code_thresholds.py` (-ISB, -ISBO): `DUALITY_IDENTITY_CHECKS: 4/4 PASS`
- `verify_entropy_reach.py` (-ISB, -ISBO): `LEMMA4_PROP5: Walsh-Hadamard exact checks=378 PASS | ODE conservation & Z-match 41/41 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25724301](https://doi.org/10.5281/zenodo.25724301) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25672225](https://doi.org/10.5281/zenodo.25672225) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25645272](https://doi.org/10.5281/zenodo.25645272) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25633284](https://doi.org/10.5281/zenodo.25633284) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25621749](https://doi.org/10.5281/zenodo.25621749) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25546798](https://doi.org/10.5281/zenodo.25546798) |

## Cite

```bibtex
@misc{jung25546797,
  author = {Jung, Henry Chan},
  title = {How far one entropy inequality reaches: CSS codes and the hashing rate of the depolarizing channel},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25724301}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

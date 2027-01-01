# Stronger Base Cases and Three-Agent Bounds for Ordinal Maximin Guarantees on Complete Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25760655](https://doi.org/10.5281/zenodo.25760655) · [All versions: 10.5281/zenodo.25553996](https://doi.org/10.5281/zenodo.25553996) · [Zenodo record](https://zenodo.org/records/25760655)

**Keywords:** graphical cake cutting, ordinal maximin share, complete graphs, fair division, sparse graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study ordinal maximin guarantees for graphical cake cutting on complete graphs K_(m) with arbitrary nonnegative, monotone, continuous valuations, building directly on the framework of Bei, Hummel, and Suksompong (arXiv:2612.14111v1). Using their notion of sufficient covers and their doubling extension (Lemma A.1), we extend the theory beyond three agents and complete graphs, establishing three results for singleton covers, two results for three agents with arbitrary connected pieces, a general-n linear lower bound, and a sparse-graph phase transition (seven main results in total). First, any edge-permutation assignment avoiding pairwise-disjoint injective n-tuples realizes n valid singleton m-partitions on a rational cut grid of denominator 2n + 1. Second, an inclusion-order pigeonhole argument shows M(n) ≤ n M(n − 1) + 1 for arbitrary singleton partitions, establishing that M(3) = 4 is exact and that the K₄ base case of Bei, Hummel, and Suksompong (Proposition 4.13) cannot be improved with n = 3. Third, we construct an explicit 66-edge cut ordering giving four singleton 12-partitions that sufficiently cover K₁₂ (zero pairwise-disjoint choices among all 11,880 injective 4-tuples), answering their K₉ base-case invitation by three additional vertices. Through Lemma A.1, this yields MMSRank (K_(m)) ≥ m − ⌈log₂(m/3)⌉ − 1 for all m ≥ 9, gaining +1 on half of every dyadic block (2^(k), 2^(k + 1)] while leaving the logarithmic gap to the m − 2 upper bound of Elkind, Segal-Halevi, and Suksompong open. Fourth, for three agents with arbitrary connected pieces, we prove MMSRank (K₅, 3) ≥ 5 and present certified finite-model enumeration (Gates 2–4) supporting the matching upper bound MMSRank (K₅, 3) ≤ 5 (the reduction from arbitrary connected pieces to the enumerated vertex-mask layouts is not yet proved in full), and—modeled on the two-agent linear bound of Bei, Hummel, and Suksompong (MMSRank (K_(m), 2) ≥ ⌊2m/3⌋ + 1)—we prove MMSRank (K_(m), 3) ≥ ⌊2m/3⌋ + 2 for every m ≥ 6, yielding m^(*)(3) ≤ 6 for the smallest complete graph where non-singleton pieces beat the singleton-partition ceiling M(3) + 1 = 5. Fifth, a short two-edge-flip argument with a Tarski-style fixed-point lemma generalizes this linear lower bound to every n ≥ 3 and m ≥ n: MMSRank (K_(m), n) ≥ ⌊(n − 1)m/n⌋ + 2, yielding unbounded linear separation from M(n) ≤ ⌊(e − 2)n!⌋ (with m^(*)(4) ≤ 23 and m^(*)(5) ≤ 108 for beating M(n) + 1, and one vertex earlier—m = 5, 22,107—for exceeding M(n) alone). Finally, we extend the analysis to arbitrary connected graphs G = (V, E) with m = |V| vertices and M = |E| edges, establishing a sparse-graph phase transition: MMSRank(G,n) ≤ ⌈ √(2(n-1)(2M+m)+1)⌉ + 2(n-1) (so M = o(m²) forces MMSRank (G, n) = o_(n)(m)), a lower bound of order _n(√(M-m)) matching up to n-dependent factors in the regime M ≥ 2m via K_(r) with a pendant path of m − r vertices, a summary of the known constant-rank barriers (n − 1)(tw (G) + 1) + 1 = (n − 1)tw (G) + n (Bei, Hummel, and Suksompong, Theorem 4.16) and n + fvs (G) (Elkind, Segal-Halevi, and Suksompong, 2021; exact at fvs (G) = 0), and an anchor-star complete n-partite family B_(n)(m) that deletes roughly (1)/(n)C(m,2) edges from K_(m) while keeping the full linear bound ⌊(n − 1)m/n⌋ + 2. All finite checks are reproduced independently in pure-stdlib Python and float-free ISO C99 with bit-exact agreement.

Open question. Open: (1) What is the exact value of M(4) ∈ {12, …, 17}, and does M(n) grow exponentially (O(c^(n))) or super-exponentially? (2) For each fixed n ≥ 3, is the slope (n − 1)/n in Theorem (in the paper) tight, or can multi-edge flips push MMSRank (K_(m), n)/m strictly higher (and tighten m^(*)(4) ≤ 23)? (3) Does the vertex-only ceiling ⌊(5m + 4)/6⌋ at n = 3 extend to partitions allowing interior edge pieces, and what is the exact infimum Turán-type edge density ρ^(*)(n, α) ∈ (0, (n − 1)/n] for … Start here: Use and for the K₁₂ edge-permutation representation (fixing lower-to-higher orientation), and for the t = 3 kernel and tight K₆–K₉ constructions.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_stronger-base-cases-three-agent-bounds.pdf |  | `49d1635e7f4e988a884ee0e735639695e2dffa7a05ac86044537c5698c740c43` | [Zenodo](https://zenodo.org/records/25760655/files/Jung_2026_stronger-base-cases-three-agent-bounds.pdf?download=1) |
| stronger-base-cases-three-agent-bounds-reproduction-1.0.4.zip |  | `4124b26d49fb15b682c5a4b81acfc9b0a8596986e30ed95929bf45b5bb09ebcb` | [Zenodo](https://zenodo.org/records/25760655/files/stronger-base-cases-three-agent-bounds-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_general_n_two_edge.c` (-O0, -O3): `VERDICT=PASS`
- `verify_k12_cover.c` (-O0, -O3): `VERDICT=PASS_ALL`
- `verify_k5_three_agents.c` (-O0, -O3): `VERDICT=PASS`
- `verify_km_three_agents.c` (-O0, -O3): `VERDICT=PASS`
- `verify_sparse_phase_transition.c` (-O0, -O3): `ALL_SUITES_PASS`
- `CompleteGraphCover.lean`: `'BeiHummelSuksompongCompleteGraphMMS.thm14_concrete_milestones' does not depend on any axioms`
- `GeneralNTwoEdgeFlip.lean`: `'GeneralNTwoEdgeFlip.unbounded_linear_separation' depends on axioms: [propext, Quot.sound]`
- `K5ThreeAgents.lean`: `'K5ThreeAgents.subcase_4a_pigeonhole_collapse' does not depend on any axioms`
- `KmThreeAgents.lean`: `'KmThreeAgents.nonsingleton_pigeonhole_n3_check' does not depend on any axioms`
- `SparsePhaseTransition.lean`: `'SparsePhaseTransition.thm09_block_shift_impossible_nat' depends on axioms: [propext, Quot.sound]`
- `check_k12_orientation.py` (-ISB, -ISBO): `orientation from higher vertex: injective vertex choices checked 11880, pairwise-disjoint choices = 177`
- `verify_general_n_two_edge.py` (-ISB, -ISBO): `VERDICT=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25760655](https://doi.org/10.5281/zenodo.25760655) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25635053](https://doi.org/10.5281/zenodo.25635053) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25621136](https://doi.org/10.5281/zenodo.25621136) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25555921](https://doi.org/10.5281/zenodo.25555921) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25553997](https://doi.org/10.5281/zenodo.25553997) |

## Cite

```bibtex
@misc{jung25553996,
  author = {Jung, Henry Chan},
  title = {Stronger Base Cases and Three-Agent Bounds for Ordinal Maximin Guarantees on Complete Graphs},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25760655}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

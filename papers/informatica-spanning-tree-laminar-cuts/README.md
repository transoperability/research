# Laminarity of cuts smaller than 3t/2 in graphs with t edge-disjoint spanning trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.13 · 2026-12-28 · Preprint · 21 pages

[Version DOI: 10.5281/zenodo.25691385](https://doi.org/10.5281/zenodo.25691385) · [All versions: 10.5281/zenodo.24811952](https://doi.org/10.5281/zenodo.24811952) · [Zenodo record](https://zenodo.org/records/25691385) · [한국어](README_KO.md)

**Keywords:** Graph cuts, spanning tree packing, laminar families, parity threshold, clique-free crossing graph, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For Klein, Olver and Yeoh’s Conjecture 1.2, one laminar family suffices for cuts of size at most (2 − ε)t when ε > 1/2 in a multigraph with t ≥ 1 edge-disjoint spanning trees: contracting the four regions of two crossing cuts yields sum at least 3t. The same count bounds m cuts covering (r − 1)t edges across an r-partition. The Lean 4 kernel checks three arithmetic lemmas, and exact enumeration finds zero crossing pairs below 3t/2 on six graphs. At ε = 1/2, the companion manuscript uses two laminar families and needs both for t = 2; equality d₁ + d₂ = 3t forces e_(AC) = e_(BD) = 0 and three contracted edges per tree, so for odd t cuts ≤ 3t/2 form one laminar family, while M_(4, 2k) achieves equality for every even t = 2k. For 0 < ε < 1/2, by the clique count in the proof of Lemma 3.8 of, any m ≥ 2 pairwise crossing shores avoiding v₀ satisfy ∑_j=1^m δ(S_j) ≥ (2m-1)t, making the crossing graph K_(m)-free for ε > 1/m (and at ≤ (2 − 1/m)t when m ∤ t, tight on M_(m + 2, mk)). For any crossing subgraph H on n cuts, ∑_j=1^n δ(S_j) ≥ (2n-α(H))t gives α(H) ≥ ⌈εn⌉, forbids C_(2k + 1) for ε > k/(2k + 1), and is tight on M_(m + 2, mk)^((r)). Every cut ≤ (2 − ε)t lies in at least r = ⌈εt⌉ tree-induced laminar families I(T_(q)), giving χ_(f)(G_(cr)(ℱ)) ≤ t/r ≤ 1/ε, a weighted dual ∑w_(j)|δ(S_(j))| ≥ (2W − α_(w)(H))t, and a min (⌊(1 − ε)t⌋ + 1, peeling) bound. Weighted-average cut bounds ≤ (2 − ε)Wt yield α_(w)(H) ≥ εW even with cuts > 2t, and non-divisible t = mk + c (1 ≤ c ≤ m − 1) force χ_(f)(H) ≤ m − (m − c)/(k + 1) < m. Finally, |δ(S)| ≤ (2 − ε)t ⇔ |δ(S)| ≤ 2t − r forces χ(H) = 1 for 2r > t, bipartite collapse χ(H) ≤ 2 for t = 2r, and odd girth ≥ 2k₀ + 3 whenever k₀t < (2k₀ + 1)r. Furthermore, contracted Venn atoms satisfy ∑_j=1^n δ(S_j) ≥ t(-1) (giving |𝒜| ≤ ⌊n(2 − r/t)⌋ + 1), and at t = 2r every nontrivial component of H has exact cut size 3r and complementary r-tree incidence sets Q(S), so any single packed tree T_(q) yields a constructive 2-laminar partition (I(T_(q)), ℱ I(T_(q))). More generally, for all t ≥ 2r, choosing r-subsets of Q(S) defines a graph homomorphism G_(cr)(ℱ) → KG(t, r) into the Kneser graph, which yields a constructive (t − 2r + 2)-laminar partition for every (t − 2r + 1)-subset J ⊆ {1, …, t} (strictly improving the pigeonhole bound t − r + 1 by r − 1 for r ≥ 2) and unifies the discrete odd-girth hierarchy via KG(t, r). Finally, threshold slack s(S) = (2t − r) − |δ(S)| ≥ 0 sharpens the tree-incidence lower bound to |Q(S)| ≥ r + s(S), giving heterogeneous complement laminarity for s(S) ≥ k/2 at |J| = t − 2r + 1 − k, forcing exact zero-slack rigidity and α(C_(2j + 1)) = j per tree on every odd cycle at the boundary jt = (2j + 1)r, and establishing simultaneous triangle-free 3-chromatic and fractional sharpness ω(H) = 2 < 3 = χ(H) = t − 2r + 2 with χ_(f)(H) = 5/2 = t/r on C₅⁽⁴⁾ at (t, r) = (5, 2).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| informatica-spanning-tree-laminar-cuts-reproduction-1.0.13.zip |  | `608ed10418fbf7e9cee7895a41620a225b56fa313c9c3132707430d0527c368b` | [Zenodo](https://zenodo.org/records/25691385/files/informatica-spanning-tree-laminar-cuts-reproduction-1.0.13.zip?download=1) |
| Jung_2026_informatica-spanning-tree-laminar-cuts.pdf |  | `901440688ce5cff80ff48aea35fbecf6c4fc9a6cb01f5534135297a949e96160` | [Zenodo](https://zenodo.org/records/25691385/files/Jung_2026_informatica-spanning-tree-laminar-cuts.pdf?download=1) |

## Machine check before release

- `SpanningTreeLaminarCuts.lean`: `'SpanningTreeLaminarCuts.multi_atom_cross_bound' depends on axioms: [propext, Quot.sound]`
- `verify_average_cut_and_lpd_collapse_v106.py` (-ISB, -ISBO): `ALL_V106_VERIFIED`
- `verify_bipartite_rigidity_v108.py` (-ISB, -ISBO): `BIPARTITE_RIGIDITY_PASS hamming=(4/4,5/6,7/7) M4_2=(5, 1, 2) M4_4=(5, 1, 2) M2_4_4=(10, 2, 4) M4_6=(5, 1, 2) threshold_v`
- `verify_fractional_laminarity.py` (-ISB, -ISBO): `FRACTIONAL_LAMINARITY_PASS M2_4_2(n=10,t=2,r=1,keep=2) M2_5_3(n=14,t=3,r=1,keep=3) M3_4_2(n=15,t=2,r=1,keep=2) M2_4_4(n=`
- `verify_hereditary_independence.py` (-ISB, -ISBO): `HEREDITARY_INDEPENDENCE_PASS M^(2)_4,2 (n=4,alpha=2,sum=12) M^(2)_5,3 (n=6,alpha=2,sum=30) M^(3)_4,2 (n=6,alpha=3,sum=18`
- `verify_integrality_collapse_v107.py` (-ISB, -ISBO): `INTEGRALITY_COLLAPSE_PASS cap_checks=72 pairs=105 sub_bip=56 bip=7 odd_girth=339 threshold_violation_checks=2`
- `verify_kneser_homomorphism_v109.py` (-ISB, -ISBO): `KNESER_HOMOMORPHISM_PASS M4_4=(5, 1, 4, 2, 3) M2_4_4=(10, 2, 4, 2, 3) M5_6=(7, 3, 20, 4, 5) M6_8=(9, 6, 56, 6, 7) M2_5_4`
- `verify_laminar_cuts.py` (-ISB, -ISBO): `SUMMARY: 6/6 PASS`
- `verify_m_clique_thresholds.py` (-ISB, -ISBO): `M_CLIQUE_PASS M4_t2(m=2:lt=1/0,le=5/1) M4_t4(m=2:lt=1/0,le=5/1) M5_t3(m=3:lt=4/0,le=7/1) M5_t6(m=3:lt=4/0,le=7/1) M6_t4(`
- `verify_parity_and_witnesses.py` (-ISB, -ISBO): `PARITY_WITNESS_PASS M4_t2(lt=1/0,le=5/1) M4_t4(lt=1/0,le=5/1) G9_t3(lt=3/0,le=3/0)`
- `verify_slack_rigidity_c5_v110.py` (-ISB, -ISBO): `SLACK_RIGIDITY_C5_PASS M5_6=(7, 4, 3, 42) M6_8=(9, 5, 6, 219) M2_5_4=(10, 6, 0, 5) G9_3=(4, 3, 0, 7) C5_4_slack=(10, 0, `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.13 | 2026-12-28 | [10.5281/zenodo.25691385](https://doi.org/10.5281/zenodo.25691385) |
| 1.0.12 | 2026-12-27 | [10.5281/zenodo.25686156](https://doi.org/10.5281/zenodo.25686156) |
| 1.0.11 | 2026-12-27 | [10.5281/zenodo.25672904](https://doi.org/10.5281/zenodo.25672904) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24985271](https://doi.org/10.5281/zenodo.24985271) |

## Cite

```bibtex
@misc{jung24811952,
  author = {Jung, Henry Chan},
  title = {Laminarity of cuts smaller than 3t/2 in graphs with t edge-disjoint spanning trees},
  year = {2026},
  version = {1.0.13},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25691385}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

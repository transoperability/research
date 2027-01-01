# Global Stability Closure at delta <= 714 and the U13 Phase Transition for Five-Uniform Families with Matching Number Three

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25448512](https://doi.org/10.5281/zenodo.25448512) · [All versions: 10.5281/zenodo.25396565](https://doi.org/10.5281/zenodo.25396565) · [Zenodo record](https://zenodo.org/records/25448512)

**Keywords:** Erdos matching conjecture, Five-uniform hypergraphs, Kruskal-Katona shadow, Exact computer-assisted proof, Stability threshold, B2AGI, Transoperability, Theory of Transoperability, ToT, Erd\Hos matching conjecture, Kruskal--Katona shadow

## Abstract

We integrate and extend the exact finite stability theory for 5-uniform set families ℱ ⊆ C([n], 5) containing no four pairwise disjoint edges (ν(ℱ) ≤ 3) at the critical parameter n = 23, where the star extremal family 𝒜₂₃ meets the asymptotic boundary n = (5)/(3)sk - (2)/(3)s of Frankl and Kupavskii. Building on the earlier archive (Concept DOI 10.5281/zenodo.25082789), we present three machine-checked results: (1) complete global closure of the HF₂₁₆ branch through deficit δ ≤ 714 (+2 over δ ≤ 712) via 1,999 exhausted search nodes across all four minimal-pair bases with minimum margin +4 and zero failures, independently verified in Lean 4, exact-integer Python, and ISO C99; (2) exact identification of the δ = 715 phase transition inside the 13-element union U₁₃ = {0, …, 12}, where the canonical core mask 159 has disjoint missing-pair hitting number τ(E₁₅₉) = 5 > 3, blocking every 1-element (0/286) and 2-element (0/715) exterior extension while passing all 78/78 interior pairs, with exact local pair-constraint deletion thresholds of 2 (t = 1) and 3 (t = 2); and (3) explicit 774-set local witnesses attaining negative shadow margins H − R − D = 545 − 78n ∈ {−1, −79, −157, −235} for n ∈ {7, 8, 9, 10}, proving that no universally positive bound on |H|−|R| exists within the local marginal model alone. Complementary asymptotic proofs for large n (Iarovikova et al., arXiv:2612.23446) and large s (Chi, Sun, and Wang, arXiv:2610.16203) leave the exact finite stability barrier at n = 23 open; global closure of δ = 715 remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_global-stability-closure-at-delta-714.pdf |  | `043fc847225c62d8b9feef748f258705f0457ec2d437b8a27ec8df6e948ca9a2` | [Zenodo](https://zenodo.org/records/25448512/files/Jung_2026_global-stability-closure-at-delta-714.pdf?download=1) |
| global-stability-closure-at-delta-714-reproduction-1.0.1.zip |  | `4f1002c43d5b3ef071fd4ed9c9931b6cd01c85098333f02afa709f772e0edb24` | [Zenodo](https://zenodo.org/records/25448512/files/global-stability-closure-at-delta-714-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verify_quin15_integration.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Flagship0225Sortie339.lean`: `compiled, no output`
- `verify_flagship02_sortie339.c` (-O0, -O3): `SORTIE339_C99_UBSAN_PASS n712=321(mg=4) n713=1711(mg=4) n714=1999(u13=1695,mg=4,fail=0) neg_715_fail=1 neg_o55=-5 neg_o7`
- `verify_flagship02_sortie339.py` (-ISB, -ISBO): `SORTIE339_PY_5ZERO_PASS ast=(0, 0, 0, 0, 0, 0) g1_714={'i714': 370, 'o54_714': 5, 'c10_714': 5, 'c11_714': 224, 'neg_o55`
- `verify_quin15_integration.py` (-ISB, -ISBO): `QUIN15_INT_PASS b19=11628 fk_n=23 n20_23=[9316, 11781, 14706, 18145] d58=2380 h774=3060 u13_margins=[-1, -79, -157, -235`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25448512](https://doi.org/10.5281/zenodo.25448512) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25396566](https://doi.org/10.5281/zenodo.25396566) |

## Cite

```bibtex
@misc{jung25396565,
  author = {Jung, Henry Chan},
  title = {Global Stability Closure at delta <= 714 and the U13 Phase Transition for Five-Uniform Families with Matching Number Three},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25448512}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

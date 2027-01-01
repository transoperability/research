# Disjoint (2)-loop covers on six symbols

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-28 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25696367](https://doi.org/10.5281/zenodo.25696367) · [All versions: 10.5281/zenodo.24706286](https://doi.org/10.5281/zenodo.24706286) · [Zenodo record](https://zenodo.org/records/25696367) · [한국어](README_KO.md)

**Keywords:** superpermutations, exact covers, permutation graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The 2-loops in the counting argument of Houston, Pantone and Vatter form exactly 10,068 disjoint covers of the 120 cyclic classes of permutations on six symbols, with 24 loops in each cover. Once an entry permutation is chosen, the traversal of a loop fixes its exit. We join exits to entries by transitions that advance three positions and find that the longest chain through distinct loops visits four loops, whereas a zero-slack walk of length 867 would need a full chain of 24 loops. A deterministic enumeration checked every cover and searched for chains from every entry, and a scan of Houston’s word of length 872 found all 720 permutations. For every n ≥ 4, any equality-case word of length n! + (n − 1)! + (n − 2)! + n − 3 is forced to use (n − 2)! pairwise disjoint 2-loops and transitions of weight at most three, and across all 10,068 covers on six symbols the entry graphs split into 120 acyclic graphs of maximum chain length 3 and 9,948 graphs whose only directed cycles are 72,720 4-cycles. We prove unconditionally that for every n ≥ 4, zero slack and pairwise disjointness force every 1-cycle to be traversed completely before departure, every weight-two transition to remain inside its 2-loop, and every 2-loop to follow the standard deterministic traversal from entry to exit before exiting via weight three; hence any equality-case word induces a full chain of length (n − 2)!. Combined with the 0 full chains at n = 5 and n = 6, this gives an explicit cover-and-chain proof of L(5) ≥ 153 and L(6) ≥ 868; the +1 improvement of the counting bound is due to Houston (recorded in), and L(5) = 153 is Chaffin’s exhaustive result. Under symbol relabeling, the 120 acyclic covers form a single orbit with stabilizer size 6. Ruling out walks with at least 25 loops or positive slack up to 4 remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_lingua-superperm-n6.pdf |  | `4e7b34a30b8a4b55530b6a514d1c1bce7e16fce08f3c0fef0712cecf9ff6fc5e` | [Zenodo](https://zenodo.org/records/25696367/files/Jung_2026_lingua-superperm-n6.pdf?download=1) |
| lingua-superperm-n6-reproduction-1.0.8.zip |  | `6d62fbe13b5eaef9ae862da4aac83db3a0804dc953a604cb86af8b73bb9df345` | [Zenodo](https://zenodo.org/records/25696367/files/lingua-superperm-n6-reproduction-1.0.8.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `audit_hpv_slack.py` (-IB, -IBO): `2-LOOP SET COVER n=6 (N=720, num_2loops=144, size_each=30, (n-2)!=24): status=0 opt=24.00000000000001`
- `solve_s6_covers.py` (-IB, -IBO): `SUMMARY S_6: total_covers=10068, w2_inter>0=0, ham_path_24=0`
- `superperm_hk.py` (-IB, -IBO): `  n=5 HELD-KARP EXACT=147.000000 (iters=6, cuts=44, time=0.78s)`
- `verify_intra_loop_rigidity_105.py` (-IB, -IBO): `ALL_105_CHECKS_PASS`
- `verify_superperm_n6.py` (-IB, -IBO): `ALL CHECKS PASS (0 FAIL, elapsed=2.89s) -> ALL_VERIFIED`
- `verify_zero_slack_rigidity.py` (-IB, -IBO): `ZERO_SLACK_RIGIDITY_VERIFIED (-O IMMUNE): n_range=4..10 covers=10068 total_edges=656640 dag_len3=120 cyc4_len4=9948 tota`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-28 | [10.5281/zenodo.25696367](https://doi.org/10.5281/zenodo.25696367) |
| 1.0.7 | 2026-12-27 | [10.5281/zenodo.25680649](https://doi.org/10.5281/zenodo.25680649) |
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25674970](https://doi.org/10.5281/zenodo.25674970) |

## Cite

```bibtex
@misc{jung24706286,
  author = {Jung, Henry Chan},
  title = {Disjoint (2)-loop covers on six symbols},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25696367}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Minimum exteriors for attached-path sharpness in zero forcing with three and four faults

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-31 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25817876](https://doi.org/10.5281/zenodo.25817876) · [All versions: 10.5281/zenodo.24881054](https://doi.org/10.5281/zenodo.24881054) · [Zenodo record](https://zenodo.org/records/25817876) · [한국어](README_KO.md)

**Keywords:** fault-tolerant zero forcing, forts, attached paths, graph enumeration, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the fault-tolerant zero forcing number of Brown, Hunnell, Toomer-Sanders and Weber, the smallest exterior on which extending an attached path from six to seven internal vertices changes the three-fault value has order 8. With four faults, the corresponding minimum is 10 for the extension from eight to nine internal vertices. The two exteriors have forcing numbers 11, 12, 12 at six through eight internal vertices and 15, 16, 16 at eight through ten, respectively. A dynamic program evaluates the witnesses, and exhaustive enumeration excludes smaller exteriors. A separate pure-Python computation tests minimal-fort intersections to check the values on both sides of each jump. Extending the same pendant construction gives a 12-vertex witness Q₅ for five faults with forcing numbers 19, 20, 20 at ten through twelve internal vertices, and a 14-vertex witness Q₆ for six faults with forcing numbers 23, 24, 24 at twelve through fourteen internal vertices, establishing upper bounds of 12 and 14 on the minimum five- and six-fault exterior orders while leaving smaller orders open. For every k ≥ 3, an explicit fort-intersection proof establishes the general upper bounds Z_(k)(G_(2k)(Q_(k))) ≤ 4k − 1 and Z_(k)(G_(r)(Q_(k))) ≤ 4k for r ∈ {2k + 1, 2k + 2}. The attached-path stabilization theorem identifies these jumps as sharp, and the earlier witnesses in the same notes have orders 9 and 13, respectively.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| fault-zero-forcing-smallest-exteriors-reproduction-1.0.3.zip | 148,210 | `3dbf61194045b5bba44faa9fe96394f7c8c2cebf641843cf7e8834e327bbfa28` | [Zenodo](https://zenodo.org/records/25817876/files/fault-zero-forcing-smallest-exteriors-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_fault-zero-forcing-smallest-exteriors.pdf](Jung_2026_fault-zero-forcing-smallest-exteriors.pdf) | 120,084 | `f57f3c8da65a80143e09cc4aa4d1cd466fc9a1ef45af5d0fc1303987bc1bd8b5` | [Zenodo](https://zenodo.org/records/25817876/files/Jung_2026_fault-zero-forcing-smallest-exteriors.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ext.c` (-O1, -O3): `n=8 t=5 r=8 vs 9 part 0/1: internal_canon=156 graphs=1277952 pruned=1264172 inf=0 same=13780 differences 0`
- `ext_sym.c` (-O0, -O3): `n=9 t=5 r=8 vs 9 part 31/64: internal_canon=1044 graphs=264192 pruned=260712 inf=0 same=3480 differences 0`
- `fort.c` (-O0, -O3): `t=5 q=10 r=9 N=19 minimal_forts=111 min_fort=5 witness_ok=1 size_15_checked=3876 feasible_found=0 -> Z EXACT`
- `fzf.c` (-O0, -O3): `n=7 t=4 r=6 vs 7: canonical exteriors 13128, differences 0`
- `zk.c` (-O0, -O3): `t=5 q=10 r=10 N=20 Z=16 wit=131067`
- `verify.py` (-ISB, -ISBO): `ALL PASS`
- `verify_c5.py` (-ISB, -ISBO): `C5 ALL PASS`
- `verify_witnesses_pure.py` (-ISB, -ISBO): `FZF_PURE_PASS witnesses=12 negative_controls=3 ast=clean`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25817876](https://doi.org/10.5281/zenodo.25817876) |

## Cite

```bibtex
@misc{jung24881054,
  author = {Jung, Henry Chan},
  title = {Minimum exteriors for attached-path sharpness in zero forcing with three and four faults},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25817876}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

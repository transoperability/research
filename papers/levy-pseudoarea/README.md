# An unrestricted pseudo-area upper bound and a noncyclic pentagon

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-15 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25228363](https://doi.org/10.5281/zenodo.25228363) · [All versions: 10.5281/zenodo.24750609](https://doi.org/10.5281/zenodo.24750609) · [Zenodo record](https://zenodo.org/records/25228363)

**Keywords:** polygonal geometry, pseudo-area, cyclic polygons, noncyclic counterexample, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Cutting a triangle from a convex polygon yields a strict upper bound on its area by its pseudo-area for every n ≥ 5. A strictly convex noncyclic pentagon satisfies both of Lévy’s bounds, answering the converse question in Section 5 of Chouikha (arXiv:2611.36157). This revision proves stability under coordinate perturbations of size 1/1000 and constructs infinitely many pairwise non-similar integer examples. It does not establish the general cyclic lower bound.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_levy-pseudoarea.pdf](Jung_2026_levy-pseudoarea.pdf) | 146,660 | `843a52cce55ca0dd888770345cc307c4701cfc2373a92787997567abf17982c2` | [Zenodo](https://zenodo.org/records/25228363/files/Jung_2026_levy-pseudoarea.pdf?download=1) |
| levy-pseudoarea-reproduction-1.0.3.zip | 168,402 | `7171de0b20c26d20030d8064bec5f54fd17a85f42c50ec51cf2f3c85128d86ae` | [Zenodo](https://zenodo.org/records/25228363/files/levy-pseudoarea-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_levy_pseudoarea_20261202.py` (-ISB, -ISBO): `LEVY_PASS checks=30 fails=0 superadd_witnesses=7 ce_phi_sq=1344/1369 thm22_bug_n=3..50 positive_controls=3 negative_cont`
- `verify_perturbation_and_family_v1.py` (-ISB, -ISBO): `PERTURB_FAMILY_PASS checks=21 fails=0 eps=1/1000 det_err_ceil=398 phi_sq_lb_num=74526738088189052798000 family_samples=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25228363](https://doi.org/10.5281/zenodo.25228363) |

## Cite

```bibtex
@misc{jung24750609,
  author = {Jung, Henry Chan},
  title = {An unrestricted pseudo-area upper bound and a noncyclic pentagon},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25228363}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Conflict covers and leave-one-out masking in cognate alignments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-16 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25245760](https://doi.org/10.5281/zenodo.25245760) · [All versions: 10.5281/zenodo.24704776](https://doi.org/10.5281/zenodo.24704776) · [Zenodo record](https://zenodo.org/records/25245760) · [한국어](README_KO.md)

**Keywords:** sound correspondences, cognate alignments, leave-one-out validation, conflict covers, vertex cover, NP-completeness, mixed-integer linear programming, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Blum and List identify co-occurring irregular words as a limitation of leave-one-out detection in cognate alignments. For a fixed correspondence pattern, some single-word deletion restores compatibility at a site exactly when at most one doculect conflicts with the pattern. A disagreement survives until its doculect is masked, so restoring an alignment with fixed patterns requires deleting the union of the conflicts with the selected patterns. By contrast, when each site supplies a separate list of just two candidate patterns, deciding whether a deletion set of size at most k restores compatibility is NP-complete by reduction from Vertex Cover: doculects represent vertices, sites represent edges, and each edge's two candidates conflict with its endpoints, so admissible deletions coincide with vertex covers. This complexity bound applies strictly to the abstract per-site candidate-list model and is not extrapolated to corpus-derived candidate sets or actual pretraining procedures. The Lean 4 kernel checks the sitewise and simultaneous compatibility equivalences, the singleton restoration and obstruction implications, and the deletion assertions for a symmetric column with two disjoint minimum pairs; the NP-completeness reduction is proved in the text. Blum and List's 200-concept simulation replaces one word per target. In our ten-doculect adaptation, leave-one-out and joint deletion each recover 40/40 single replacements. Joint deletion recovers 40/40 pairs perturbed at shared sites and 31/40 pairs perturbed at disjoint sites. Leave-one-out gives no score gain for the shared-site pairs and identifies one member of each disjoint-site pair. The simulation script checks these summaries against the archived witness. Joint deletion with clique-based imputation on empirical wordlists remains open.
Open question. Incorporating clique-based imputation into the subset objective and evaluating pair recovery on the 20 LexiBank v2.1 CogCore wordlists, covering 576 languages, remain open. Start from: verification/verify_lingua_copar_v2.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_lingua-copar-loo-masking.pdf](Jung_2026_lingua-copar-loo-masking.pdf) | 141,755 | `md5:027540fa085517e5df0f8962213e0147` | [Zenodo](https://zenodo.org/records/25245760/files/Jung_2026_lingua-copar-loo-masking.pdf?download=1) |
| lingua-copar-loo-masking-reproduction-1.0.2.zip | 173,166 | `md5:0c250184d6f14b55bf4d9618297ebf5e` | [Zenodo](https://zenodo.org/records/25245760/files/lingua-copar-loo-masking-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25245760](https://doi.org/10.5281/zenodo.25245760) |
| 1.0.1 | 2026-12-08 | [10.5281/zenodo.24976388](https://doi.org/10.5281/zenodo.24976388) |
| 1.0.0 | 2026-12-01 | [10.5281/zenodo.24704777](https://doi.org/10.5281/zenodo.24704777) |

## Cite

```bibtex
@misc{jung24704776,
  author = {Jung, Henry Chan},
  title = {Conflict covers and leave-one-out masking in cognate alignments},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25245760}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

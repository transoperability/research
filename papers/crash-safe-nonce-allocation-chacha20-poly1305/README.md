# Crash-Safe Nonce Allocation for ChaCha20–Poly1305

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-09 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25014446](https://doi.org/10.5281/zenodo.25014446) · [All versions: 10.5281/zenodo.24872802](https://doi.org/10.5281/zenodo.24872802) · [Zenodo record](https://zenodo.org/records/25014446) · [한국어](README_KO.md)

**Keywords:** authenticated encryption, nonce allocation, crash recovery, state invariant, Lean, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

RFC 8439 requires a distinct nonce for every ChaCha20–Poly1305 encryption under the same key. We specify a counter allocator that persists the exclusive upper endpoint of a grant before issuing any nonce from it. Restart discards the volatile grant and resumes at the persisted endpoint. An invariant proves freshness and capacity for every modeled execution. An injective encoding separates sender namespaces. Lean checks the invariant and encoding, and a separate finite replay explores 967 states and 2,281 transitions, including exhaustion and stale-state controls. The guarantee assumes atomic, durable persistence and distinct sender identifiers per key.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_crash-safe-nonce-allocation-chacha20-poly1305.pdf](Jung_2026_crash-safe-nonce-allocation-chacha20-poly1305.pdf) | 56,047 | `md5:fc4d50faa4164621a440cf0e0513e102` | [Zenodo](https://zenodo.org/records/25014446/files/Jung_2026_crash-safe-nonce-allocation-chacha20-poly1305.pdf?download=1) |
| crash-safe-nonce-allocation-chacha20-poly1305-1.0.2.zip | 64,559 | `md5:584bd45b617a3e5ff9079faf17cae416` | [Zenodo](https://zenodo.org/records/25014446/files/crash-safe-nonce-allocation-chacha20-poly1305-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.25014446](https://doi.org/10.5281/zenodo.25014446) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24984246](https://doi.org/10.5281/zenodo.24984246) |
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24872803](https://doi.org/10.5281/zenodo.24872803) |

## Cite

```bibtex
@misc{jung24872802,
  author = {Jung, Henry Chan},
  title = {Crash-Safe Nonce Allocation for ChaCha20–Poly1305},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25014446}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

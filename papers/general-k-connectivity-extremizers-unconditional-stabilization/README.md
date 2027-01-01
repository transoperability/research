# General k-Connectivity Extremizers and Unconditional Stabilization Thresholds in Multi-Bridge Coalition Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25320341](https://doi.org/10.5281/zenodo.25320341) · [All versions: 10.5281/zenodo.25320340](https://doi.org/10.5281/zenodo.25320340) · [Zenodo record](https://zenodo.org/records/25320341)

**Keywords:** hedonic games, average equal treatment, strict core, k-connectivity, unconditional threshold, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Answer. For every κ ≥ 3, n_(C) ≥ κ + 1, and Δ ∈ {κ, …, n_(C) − 1}, both κ-edge-connected and κ-vertex-connected cores C of order n_(C) with Δ(C) ≥ Δ share the exact worst-case top-b degree sum Φ_(κ)(n_(C), Δ, b) = (κ + 1) + κ(b − 1) if Δ = κ and κn_(C) is odd, and Δ + κ(b − 1) + 1_(b ≥ 2)[(Δ + κ(n_(C) − 1)) mod 2] otherwise. Defining the unconditional connectivity threshold κ^(*)(M, N):= min {κ: Δ_(κ)^(*)(M, N) = κ} as the minimum core connectivity guaranteeing k_(min)^(multi)(M, C) = k_(ILP)(M, N) with no extra Δ(C) hypothesis, we obtain κ^(*)(K_(2, 2, 2), 6 + n_(C)) = 4 for n_(C) ∈ {5, 6, 7}, κ^(*)(K_(2, 2, 2), 16) = 5, and κ^(*)(K_(2, 2, 2), 6 + n_(C)) = 1 for n_(C) ∈ {14, 19}. Method. We generalize the Handshaking-Lemma parity proof from the κ = 3 baseline to all κ ≥ 3 and pair it with deterministic Havel–Hakimi plus 2-switch κ-connected graph realization. Verification. Exact rational verification in Python (fractions.Fraction, zero floating-point arithmetic, zero division operators) confirms 28, 932 extremal bounds across all 32, 768 graphs on n_(C) = 6 for κ ∈ {3, 4, 5}, 379 deterministic κ-vertex-connected realizations across κ ∈ {4, 5, 6} and n_(C) ∈ {κ + 1, …, 10}, 4 exact-payoff κ^(*) checks on K_(2, 2, 2), and 2 negative controls with zero dual-mode (-I -B vs. -I -B -O) discrepancy. Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT, average equal treatment, strict core, κ-connectivity, unconditional threshold.
Open question. Beyond extending the payoff-gap threshold to irregular modules M with degree-class-specific demands T_(x)(b(x)) as noted above, determining whether (Δ, (κ + 1)^(ϵ), κ^(n_(C) − 1 − ϵ)) remains κ-vertex-connectedly realizable for all κ ≥ 7 and n_(C) ≥ κ + 1 without extra-chord obstructions remains open.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_general-k-connectivity-extremizers-unconditional-stabilization.pdf](Jung_2026_general-k-connectivity-extremizers-unconditional-stabilization.pdf) | 86,920 | `md5:ae1382c6409dae6ce0137dcb44a43f9a` | [Zenodo](https://zenodo.org/records/25320341/files/Jung_2026_general-k-connectivity-extremizers-unconditional-stabilization.pdf?download=1) |
| general-k-connectivity-extremizers-unconditional-stabilization-reproduction-1.0.0.zip | 93,221 | `md5:c79762b38da2644ea4bf052bc1f9121c` | [Zenodo](https://zenodo.org/records/25320341/files/general-k-connectivity-extremizers-unconditional-stabilization-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_general_kappa.py`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25320341](https://doi.org/10.5281/zenodo.25320341) |

## Cite

```bibtex
@misc{jung25320340,
  author = {Jung, Henry Chan},
  title = {General k-Connectivity Extremizers and Unconditional Stabilization Thresholds in Multi-Bridge Coalition Games},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25320341}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

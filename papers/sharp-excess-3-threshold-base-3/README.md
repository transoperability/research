# Sharp Excess-3 Threshold, Base-3 Characterization, and Exact Mod-81 Sign Law for the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25669058](https://doi.org/10.5281/zenodo.25669058) · [All versions: 10.5281/zenodo.25643879](https://doi.org/10.5281/zenodo.25643879) · [Zenodo record](https://zenodo.org/records/25669058)

**Keywords:** Luce model, mixture of Luce models, odd cycles, Laurent expansion, 3-adic valuation, Kummer theorem, Wilson theorem, Frobenius congruence, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the odd-cycle Luce-mixture trisecant curve W_(*)(v) = v r(1/v)² over Q(√(6)), our exact all-order mod 81 closed form y(σ):= r^(b)(3σ) √(1+σ/2) + 27 δ(σ) 81 with δ(σ) (σ^2+σ^3+σ^5)∑_m=0^∞ C(2m,m)σ^3m 3 previously refuted both the all-order Kummer 3-adic valuation law v₃(y_(k)) = v₃C(2⌊k/3⌋, ⌊k/3⌋) and length-3 block constancy via the infinite family m = 81q^(′) + 41 (smallest counterexample m = 41, k = 123). Here we resolve the exact boundary left open by that refutation: assuming the exact mod-81 closed form of (equation below), we prove that zero excess-3 cancellations ever occur. Using a four-step Wilson factorial-unit reduction, we establish the exact base-3 characterization v₃C(2m, m) = t ≥ 1 and b_(m − 1) ≢ 0 (mod 3) ⇔ m = 3^(t + 1)q^(′) + (3^(t) + 1)/2 with q^(′) ∈ {0, 1}₃^(*), and deduce for every excess-3 block (t = 3, m = 81q^(′) + 14) that y_3m27 -b_m-1, y_3m+127 b_m-1, y_3m+227 -b_m-1 3. Consequently, conditional on, v₃(y_(k)) = v₃C(2⌊k/3⌋, ⌊k/3⌋) holds for every k ≥ 0 with excess ≤ 3—making e = 3 the exact sharp threshold for the universal Kummer law. A standalone read-only verifier checks 350/350 exact assertions across dual-mode runs (-I -B and -I -B -O, stdout SHA-256 49694ebb…837d), including a 36-case general-t numerical probe and strict CLI negative-control flags.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_sharp-excess-3-threshold-base-3.pdf |  | `d5053a6fc42195374c81a9d2a8f62d0b36c36ca5c15503836f78b8af39420dc7` | [Zenodo](https://zenodo.org/records/25669058/files/Jung_2026_sharp-excess-3-threshold-base-3.pdf?download=1) |
| sharp-excess-3-threshold-base-3-reproduction-1.0.1.zip |  | `d7ff5a66209fe6becd0d6777af2c6c0f034c2cc3822a8d07629ea0dbb2ff7b29` | [Zenodo](https://zenodo.org/records/25669058/files/sharp-excess-3-threshold-base-3-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_exc3_threshold.py` (-ISB, -ISBO): `GENERAL_T_PROBE_CASES: 36/36`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25669058](https://doi.org/10.5281/zenodo.25669058) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25643880](https://doi.org/10.5281/zenodo.25643880) |

## Cite

```bibtex
@misc{jung25643879,
  author = {Jung, Henry Chan},
  title = {Sharp Excess-3 Threshold, Base-3 Characterization, and Exact Mod-81 Sign Law for the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25669058}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

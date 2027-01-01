# Constant-Size (3/4, 8)-Certificates for Clairvoyant Consistent Submodular Maximization

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2027-01-02 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25873691](https://doi.org/10.5281/zenodo.25873691) · [All versions: 10.5281/zenodo.25672101](https://doi.org/10.5281/zenodo.25672101) · [Zenodo record](https://zenodo.org/records/25873691)

**Keywords:** submodular maximization, consistent algorithms, clairvoyant certificates, recourse, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Balkanski, Dütting, Fusco, Lattanzi, Norouzi-Fard, Svensson, and Zadimoghaddam (arXiv:2611.06223v1) prove that every window instance with stages 0, …, m admits a (3/4, m + 3)-clairvoyant certificate, where the linear term m arises solely from the length of a relay chain inside their selector. We show that, conditional on the authors’ selector, every window instance with stages 0, …, m (m ≥ 0) admits a (3/4, 8)-certificate whose anchor has at most two nonzero coordinates, and every strict canonical coverage profile admits a (3/4, 7)-certificate. The argument replaces the relay chain with a safe access path of at most 4 pieces at any depth via three pillars: inclusion-exclusion edge-safety equivalence (Pillar I), a one-hop shortcut for light carriers with V_(a) ≤ 1/10 certified by four nonnegative integer polynomials (Pillar II), and a two-relay growth ceiling for V_(a) > 1/10 certified by four further nonnegative integer polynomials plus a two-case no-go argument (Pillar III). Substituting L ≤ 8 into Appendix B of arXiv:2611.06223v1 yields, as a corollary, O(ε⁻¹) union-bound tests and O(ε⁻²) worst-case recourse per arrival for large cardinality k ≥ K_(ε) = Θ(ε⁻³log (1/ε)); the small-k regime and the overall O(ε⁻³log (1/ε)) bound of Theorem 4 remain unchanged. Three explicit witnesses illustrate the limits of individual steps: Witness A (a two-relay strict canonical profile where the direct edge [e₀, e₂] attains min H₀ = 791/1080 < 3/4 at z = 17/27), Witness B (a scalar point at V_(a) = 11/100 where the Pillar II scalar sufficient inequality fails with gap −53/280000), and Witness C (a non-canonical 6-atom coverage function illustrating a multi-hop safe path). Scalar certificates, the no-go ceiling under the assumed selector fact, chain bookkeeping under hypotheses, and witness arithmetic are checked in Python and C99, with a recorded Lean 4 run; the bridge from polynomials to relay facts and to the selector remains prose.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_constant-size-3-4-8-certificates.pdf](Jung_2026_constant-size-3-4-8-certificates.pdf) | 134,241 | `a9c51fe6379526a73f208ecfe27c48ca03184b2a75af940c0c22b0e1b2c14a53` | [Zenodo](https://zenodo.org/records/25873691/files/Jung_2026_constant-size-3-4-8-certificates.pdf?download=1) |
| constant-size-3-4-8-certificates-reproduction-1.0.5.zip | 185,674 | `20e3861cee1e8db2d414dcf00f202ddc5613c177b83c847f9d095d266dcc4d0e` | [Zenodo](https://zenodo.org/records/25873691/files/constant-size-3-4-8-certificates-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `checks`, `clairvoyant_submodular_const_cert.tex`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_clairvoyant_const_cert.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_clairvoyant_const_cert.lean`: `'ClairvoyantConstCert.witness_C_coverage_numbers' does not depend on any axioms`
- `pillar2_threshold.py` (-ISB, -ISBO): `V=0.110 min gap=-7.6991e-04  at d=0.09790 q=1.46799 delta=0.02667`
- `pillar_scan.py` (-ISB, -ISBO): `Step3 (V_a>=0.30+d): feasible relays found 0 of 1774226 samples`
- `selector_climb.py` (-ISB, -ISBO): `light relays tested 2938 shortcut fails 0 best chain length 2 max heavy relays after last light 2`
- `selector_mc.py` (-ISB, -ISBO): `{'profiles': 4412, 'len>=2': 16, 'len>=3': 0, 'maxlen': 2, 'shortcut_fail': 0, 'heavy_after_light_max': 2, 'relay_edge_n`
- `verify_clairvoyant_const_cert.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`
- `witnessA_profile.py` (-ISB, -ISBO): `moved 3/40: canonical False edge[e0,e2] min (Fraction(173, 240), Fraction(7, 12))`
- `witnessB_exact.py` (-ISB, -ISBO): `M>0 (no real root => strictly safe) True 290041627/15680000000`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2027-01-02 | [10.5281/zenodo.25873691](https://doi.org/10.5281/zenodo.25873691) |
| 1.0.4 | 2027-01-02 | [10.5281/zenodo.25871175](https://doi.org/10.5281/zenodo.25871175) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25773018](https://doi.org/10.5281/zenodo.25773018) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25731568](https://doi.org/10.5281/zenodo.25731568) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25679696](https://doi.org/10.5281/zenodo.25679696) |
| 1.0.0 | 2026-12-27 | [10.5281/zenodo.25672102](https://doi.org/10.5281/zenodo.25672102) |

## Cite

```bibtex
@misc{jung25672101,
  author = {Jung, Henry Chan},
  title = {Constant-Size (3/4, 8)-Certificates for Clairvoyant Consistent Submodular Maximization},
  year = {2027},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25873691}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

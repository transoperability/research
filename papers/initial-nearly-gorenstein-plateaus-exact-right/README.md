# Initial Plateaus, the Exact Right Cliff, and the +4pL Countdown Slope Jump for T = ⟨ S, e⟩ on wR = 0

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25810582](https://doi.org/10.5281/zenodo.25810582) · [All versions: 10.5281/zenodo.25472216](https://doi.org/10.5281/zenodo.25472216) · [Zenodo record](https://zenodo.org/records/25810582)

**Keywords:** numerical semigroups, canonical trace ideal, enlarged semigroup, plateau, right cliff, countdown slope jump, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We separate two numerical semigroups on the left-only boundary w_(R) = 0 with parameters d = 2 + w_(L)m, x = p_(L)d + 2, a = x − w_(L), and e = x − d: the interval-generated semigroup S = ⟨a, a + 1, …, a + w_(L)⟩ (multiplicity a) and the enlarged semigroup T = ⟨S, e⟩ = ⟨e, a, …, a + w_(L)⟩ (multiplicity e < a). Because e ∉ S, the Apéry post-processing modulo e computes Δ_(T)(T):= |(K(T) + I(T)) I(T)| for K(T) the canonical ideal of T and I(T) = (T: K(T)), not the canonical-trace deficit Δ(S) = |tr (K(S)) C(S)| of S. For S itself, every member is nearly Gorenstein by Herzog–Hibi–Stamate (Proposition 1.4), S is Gorenstein if and only if w_(L) ∣ 2p_(L), and we prove that Δ(S_(m)) = (δ − 1)⌊(a − 2)/w_(L)⌋ with δ − 1 = (2p_(L)) mod w_(L) is purely affine in m (no plateau, cliff, or slope jump). For T = ⟨S, e⟩, we certify on the stated finite domain (139 checks) that Δ_(T)(T_(m)) exhibits an initial zero plateau on ⌊p_(L)/2⌋ + 1 ≤ m ≤ p_(L) preceded by 1 + 2(p_(L) mod 2), a right cliff w_(L)(p_(L)² − 1) − p_(L) at m = p_(L) + 1, and a +4p_(L) countdown slope jump beyond j_(max)(p_(L)) = ⌊(p_(L) − 1)/2⌋ (for example, at (w_(L), p_(L)) = (5, 6), m = 3, …, 7: Δ(S_(m)) = 38, 50, 62, 74, 86 whereas Δ_(T)(T_(m)) = 1, 0, 0, 0,169). A pure-integer, division-free verifier (sys only) certifies 150/150 checks (139 for T and 11 side-by-side direct interval checks for S); its shifted control (--negative) yields 0/150.

Open question. Plateau and cliff universality for T_(m). Prove (or find the smallest counterexample to) Δ_(T)(T_(m)) = 0 on ⌊p_(L)/2⌋ + 1 ≤ m ≤ p_(L) and Δ_(T)(T_(p_(L) + 1)) = w_(L)(p_(L)² − 1) − p_(L) for all w_(L) ≥ 3 and p_(L) ≥ 6 via the Apéry set Ap (T_(m), e).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_initial-nearly-gorenstein-plateaus-exact-right.pdf |  | `1d2a6a5edf8b2fa55afd6d46cb35f399d985ba0fb35879932d7807b45ef55646` | [Zenodo](https://zenodo.org/records/25810582/files/Jung_2026_initial-nearly-gorenstein-plateaus-exact-right.pdf?download=1) |
| initial-nearly-gorenstein-plateaus-exact-right-reproduction-1.0.1.zip |  | `088e0ea7baeb5f03a7157c97192256f59365bcbdfebec9586189c11e3cb8799c` | [Zenodo](https://zenodo.org/records/25810582/files/initial-nearly-gorenstein-plateaus-exact-right-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_boundary_deficit.py` (-ISB, -ISBO): `VERIFICATION: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25810582](https://doi.org/10.5281/zenodo.25810582) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472217](https://doi.org/10.5281/zenodo.25472217) |

## Cite

```bibtex
@misc{jung25472216,
  author = {Jung, Henry Chan},
  title = {Initial Plateaus, the Exact Right Cliff, and the +4pL Countdown Slope Jump for T = ⟨ S, e⟩ on wR = 0},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25810582}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

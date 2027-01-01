# Asymmetric Mirror-Shell Decoupling in Numerical Semigroup Trace Gaps: Separate Control by wL, wR, and Total Width W = wL + wR

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25827257](https://doi.org/10.5281/zenodo.25827257) · [All versions: 10.5281/zenodo.25469474](https://doi.org/10.5281/zenodo.25469474) · [Zenodo record](https://zenodo.org/records/25827257)

**Keywords:** numerical semigroups, canonical trace ideal, anti-canonical ideal, Apéry set, asymmetric window, decoupling, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

For an asymmetric interval S = ⟨x − w_(L), x − w_(L) + 1, …, x + w_(R)⟩ with w_(L) > w_(R) ≥ 1, total width W = w_(L) + w_(R), progression d = 2 − w_(R) + Wm, x = p_(L)d + 2, and e = x − d < x − w_(L), consider the augmented numerical semigroup T = ⟨S, e⟩ = S + eℕ, whose true multiplicity is e ∉ S. Write K = K(T) for the canonical ideal of T, I = (T: K(T)) for the anti-canonical ideal, and a_(r), c_(r), t_(r) for the least elements congruent to r (mod e) of T, I, and tr (K(T)), respectively. On a certified grid of eight asymmetric pairs (w_(L), w_(R)), p_(L) ∈ {6, 7, 8}, and m ∈ {2p_(L), 2p_(L) + 1, 2p_(L) + 2} (72 instances), we certify that the trace-gap residue set 𝒢(T) = {r ∈ {0, …, e − 1}: t_(r) = a_(r) < c_(r)} decouples into three distinct parameter roles. First, the shell-count ceiling and steady-state linear growth slope depend solely on the left half-width: C(w_(L), p_(L)) = (p_(L) − 1)w_(L) + 2. Second, the lower and upper ramp increments depend solely on the total width W = w_(L) + w_(R). Third, the endpoint steps split by side: lower right endpoints descend by d + w_(R), whereas upper right endpoints ascend by d − w_(L) while vaulting periodically across every empty mirror shell q = jp_(L) (j ≥ 1). The lowest active lower shell carries count ℓ₀ = (C mod W) + 1, the upper ramp terminates at base b = 2ℓ₀ − 1, and the number of active upper shells satisfies s_(max) = m − 2p_(L) + 2L, where L is the number of active lower shells. A pure-integer, division-free verifier (sys only) certifies 264/264 gate checks; its negative control (--negative) perturbs both counts and active keys to yield 0/264 (exit code 1), and unknown flags exit with code 2.

Open question. Uniform symbolic proof. Construct a closed-form proof of items (1)–(3) in Theorem (in the paper) directly from Ap (T; e) for general w_(L), w_(R) ≥ 1, p_(L) ≥ 4, and m ≥ 2p_(L), explaining why the ceiling depends only on w_(L) while the lower endpoint step shifts by w_(R).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_asymmetric-mirror-shell-decoupling-numerical-semigroup.pdf |  | `44053bb91e60a8b9e7242965dfe4cd16d9d1c6b830c253e88e0178f29ff3a931` | [Zenodo](https://zenodo.org/records/25827257/files/Jung_2026_asymmetric-mirror-shell-decoupling-numerical-semigroup.pdf?download=1) |
| asymmetric-mirror-shell-decoupling-numerical-semigroup-reproduction-1.0.2.zip |  | `8683657a6170e1d4d42632611274dea32a7a5f2dc6d58a5b2fcccddabc276453` | [Zenodo](https://zenodo.org/records/25827257/files/asymmetric-mirror-shell-decoupling-numerical-semigroup-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq95.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25827257](https://doi.org/10.5281/zenodo.25827257) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25470046](https://doi.org/10.5281/zenodo.25470046) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469475](https://doi.org/10.5281/zenodo.25469475) |

## Cite

```bibtex
@misc{jung25469474,
  author = {Jung, Henry Chan},
  title = {Asymmetric Mirror-Shell Decoupling in Numerical Semigroup Trace Gaps: Separate Control by wL, wR, and Total Width W = wL + wR},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25827257}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Beta-Telescoping Duality for Strongly Convex Last-Iterate SGD

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25791759](https://doi.org/10.5281/zenodo.25791759) · [All versions: 10.5281/zenodo.25791758](https://doi.org/10.5281/zenodo.25791758) · [Zenodo record](https://zenodo.org/records/25791759)

**Keywords:** strongly convex SGD, last-iterate convergence, beta-telescoping duality, anytime step sizes, fixed-horizon cooldown, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For nonsmooth μ-strongly convex, G-Lipschitz projected stochastic gradient descent (SGD) with predetermined anytime step sizes, Filippo de Feo (arXiv:2612.41420v1, 2026) established the optimal dimension-free anytime rate (log t)/t and opened the asymptotic leading-constant window [(1)/(432), 1]·(G^2)/(μ) (cutting Shamir and Zhang’s leading upper constant from 17 to 1). We introduce a β-telescoping master inequality that compresses the asymptotic limsup_t→∞ (t)/(log t)E_(t;μ,G) leading-constant window inside de Feo’s framework from [(1)/(432), 1] to [(1)/(16), (1)/(2)]·(G^2)/(μ), a 54× compression in the upper-to-lower ratio (432× → 8×). On the upper side, β_k = (k+1)(2√(log(k+2))) attains (1)/(2)(G^2)/(μ)(log t)/(t) + O(√(log t)/t) asymptotically, while the pure-integer harmonic family β_(k) = (k + 1)H_(k + 1)^(p) attains (1)/(2)(1+(1)/(p+1))(G^2)/(μ) and beats de Feo’s finite-t bound on tested horizons t ∈ {500, 1000, 5000}. On the lower side, a K-padded cone polytope sharpens de Feo’s infinitely-many-t (limsup) deterministic lower constant from (1)/(432) to (1)/(16) (27×), with dimension d = ⌊t/2⌋ + K + 1. Within the β-telescoping class at fixed horizon T, variational minimization gives T_^(T)^sto(T;μ,G)/(G^2/μ) ≤ (π^2)/(2), approached within 0.18% by the integer cubic cooldown Δβ_(k) = (k + 1)(T + 1 − k) with limit (9)/(2)log 3 < 5. Exact pure-integer rational verification reproduces all tables with identical output under -I and -O and rejects all four negative controls.

Open question. Open: (1) Can a multi-step performance-estimation potential break the β-telescoping upper barrier (1)/(2)(G^2)/(μ) for anytime strongly convex SGD, or can a coupled-quadratic lower bound push the infinitely-many-t deterministic constant above (1)/(16)(G^2)/(μ)? (2) What is the exact transition between fixed low dimension d = O(1) and the dimension-free (1)/(16)(G^2)/(μ)(log t)/(t) barrier as d → ∞? Start here: Run python3 -I -B verify_sgd_last_iterate.py from the archive root to inspect all certified rows for K ∈ {1, 2, 4, 8, 16} and T ≤ 2000.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| beta-telescoping-duality-strongly-convex-last-reproduction-1.0.0.zip |  | `223713cf4a4cc0e1d78a7f478c33db9a5b08548140af8d31c5284c8076a0c680` | [Zenodo](https://zenodo.org/records/25791759/files/beta-telescoping-duality-strongly-convex-last-reproduction-1.0.0.zip?download=1) |
| Jung_2026_beta-telescoping-duality-strongly-convex-last.pdf |  | `70939cb8b8355236410b2ef3c91da3ba7fe8d039ad1ab9feae227a084d356dd4` | [Zenodo](https://zenodo.org/records/25791759/files/Jung_2026_beta-telescoping-duality-strongly-convex-last.pdf?download=1) |

## Machine check before release

- `verify_sgd_last_iterate.py` (-ISB, -ISBO): `SGD_LAST_ITERATE_PASS_ALL=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-30 | [10.5281/zenodo.25791759](https://doi.org/10.5281/zenodo.25791759) |

## Cite

```bibtex
@misc{jung25791758,
  author = {Jung, Henry Chan},
  title = {Beta-Telescoping Duality for Strongly Convex Last-Iterate SGD},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25791759}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

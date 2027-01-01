# The Periodic Empty Mirror-Shell Lattice: Modular Wrap-Around Vaulting Across q = j pL

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25827219](https://doi.org/10.5281/zenodo.25827219) · [All versions: 10.5281/zenodo.25469384](https://doi.org/10.5281/zenodo.25469384) · [Zenodo record](https://zenodo.org/records/25827219)

**Keywords:** numerical semigroups, canonical trace ideal, anti-canonical ideal, Apéry set, mirror shell, periodic empty shells, modular wrap-around, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Earlier work on symmetric interval windows S(w, m, p_(L)) = ⟨x − w, …, x + w⟩ (d = 2 − w + 2wm, x = p_(L)d + 2, e = x − d) studied the shell decomposition modulo e over m₀ ≤ m ≤ p_(L) + 3 and left open the high-step regime m > p_(L) + 3. Because 0 < e = (p_(L) − 1)d + 2 < x − w, the modulus e does not lie in S; we therefore re-anchor all definitions to the augmented numerical semigroup T = ⟨S, e⟩ = S + eℕ, whose true multiplicity is e. Writing K = K(T) for the canonical ideal, I = (T: K(T)) for the anti-canonical ideal, and a_(r), c_(r), t_(r) for the least elements congruent to r (mod e) of T, I, and tr (K(T)), we study the trace-gap residue set 𝒢(T) = {r ∈ {0, …, e − 1}: t_(r) = a_(r) < c_(r)}, which is distinct from the full ideal difference tr (K(T)) C(T) and from S. On a certified grid of 11 parameter families (w = 1, p_(L) ∈ {9, 10}; w = 2, p_(L) ∈ {7, 8}; w = 3, p_(L) ∈ {6, 7, 8}; w ∈ {4, 5}, p_(L) ∈ {6, 7}) covering 112 active instances crossing q = p_(L), 2p_(L), 3p_(L) (plus 11 pre-onset checks at m = m₀ − 1), we prove computationally that every positive multiple q = jp_(L) is empty, active upper shells follow q(s) = p_(L) + s + j(s) with j(s) = ⌊(s − 1)/(p_(L) − 1)⌋ and modular wrap-around hi_(q(s)) = 2w(m − 1) + 1 + (s − 1)(d − w) − j(s)e, and the total residue count satisfies |𝒢(T)| = C(w, p_(L))(m − m₀) + I(w, p_(L)) with C(w, p_(L)) = (p_(L) − 1)w + 2. We also prove that the critical band index where hi_(q(1 + j(p_(L) − 1))) would fall below C(w, p_(L)) is unreachable along reachable (m, j) pairs, and state the general periodic law for all w ≥ 1, p_(L) ≥ 6, m ≥ m₀, j ≥ 1 as a conjecture. A pure-integer verifier (sys only) certifies 459/459 checks (--negative: 0/459, exit 1; unknown flags: exit 2).

Open question. Closed-form proof of the periodic emptiness. Proving Conjecture (in the paper) algebraically directly from Ap (T; e)—tracking the carry condition across e = (p_(L) − 1)d + 2—remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| periodic-empty-mirror-shell-lattice-modular-reproduction-1.0.1.zip |  | `03311ae30d2fda07ab73c8f150b9005195231d11c1cb53853d15c6b3dd989e28` | [Zenodo](https://zenodo.org/records/25827219/files/periodic-empty-mirror-shell-lattice-modular-reproduction-1.0.1.zip?download=1) |
| Jung_2026_periodic-empty-mirror-shell-lattice-modular.pdf |  | `01e5e9242191ab73ae0e8d3c88751f98455be9622b24550b678f26b98033b60a` | [Zenodo](https://zenodo.org/records/25827219/files/Jung_2026_periodic-empty-mirror-shell-lattice-modular.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq94.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25827219](https://doi.org/10.5281/zenodo.25827219) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469385](https://doi.org/10.5281/zenodo.25469385) |

## Cite

```bibtex
@misc{jung25469384,
  author = {Jung, Henry Chan},
  title = {The Periodic Empty Mirror-Shell Lattice: Modular Wrap-Around Vaulting Across q = j pL},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25827219}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

# Polytope-Sharp Depth Lower Bounds and Plaquette Dynamics for Brickwork 2-Designs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25833457](https://doi.org/10.5281/zenodo.25833457) · [All versions: 10.5281/zenodo.25806476](https://doi.org/10.5281/zenodo.25806476) · [Zenodo record](https://zenodo.org/records/25833457)

**Keywords:** unitary 2-design, brickwork circuit, partial-swap walk, plaquette dynamics, dimensional crossover, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Cho, Go, Jeong, Lim, and Oh (arXiv:2612.39505v1, 23 December 2026) prove that ancilla-free 2D brickwork circuits of Haar-random two-qubit gates on n ≥ 3 qubits satisfy an expected-depth lower bound 𝔼[d] ≥ log₅(n/(18ϵ_(des))) (Theorem 2) and, under independent uniform sampling of the four 2D brickwork matchings, d≥(log_2(8/5))/(4)n≈ 0.16952 n (Proposition 2). We establish four exact results sharpening these bounds within clearly stated scopes (no competing follow-up was found in a limited search of arXiv, Zenodo, OpenAlex, and public repositories as of December 2026). First (), sharpening Lemmas 19 and 20 within the single-edge (p₀, p₁, p₂) complement-symmetry polytope gives contraction factor c_n=(2^n-4)/(5(2^n-1)), base B_n=(5(2^n-1))/(2(2^n-4)) 5/2, and prefactor P_(n) > 1/18 (P_(n) ↑ 1/6): a 1.756× asymptotic slope (over Theorem 2’s log₅ bound) and 3.00× prefactor gain, plus the shortest-path diamond-norm bound (2^n-2)/(2(2^n+1))c_n^D. Second (), on a 2 × 2 plaquette C₄, the 16-state partial-swap walk collapses onto a symmetric 2-state non-absorbing subspace, yielding exact run-count law Z(C_4;s)=(2)/(17)(1+(9)/(25)(8/25)^s-1) and uniform i.i.d. law Z_iid(C_4,d)=(2)/(17)(1+(9)/(25)(33/50)^d-1). Third (), via explicit Z–Z₀ relative-error bridging and component factorization on periodic even 2D lattices (L_(x), L_(y) ≥ 2, (L_(x), L_(y)) ≠ (2, 2)), plaquette pairs yield d≥(log_2(32/17))/(4)n≈ 0.22813 n (+34.58% over Proposition 2’s constant) and keep linear depth d>(log_2(32/17))/(4log_2 3)n+log_332≈ 0.14394 n+0.369 under non-backtracking sampling where Proposition 2 vanishes. Fourth (), within the distinct-axis matching-subset obstruction family on periodic even D-dimensional lattices, 2 × 2 plaquettes (r^(*)(D) = 2) strictly beat dimers (r = 1) for D ∈ {2, 3, 4} while dimers are optimal for all D ≥ 5 (crossover D_(crit) ≈ 4.1614).

Open question. Open: (1) Memory one suffices if transitions may be forbidden: the cyclic order H₀, V₀, H₁, V₁ with uniformly random start covers all bonds in every four-layer block, so Theorem 1 of [cited in the paper] gives depth O(log (n/ϵ_(des))). By contrast, take M₁ uniform, M₂ uniform among the other three, and each later layer uniform among the two matchings different from the previous two. For d ≥ 2, with probability 2^(1 − d) only H₀, H₁, V₀ occur; the periodic lattice then splits into L_(y)/2 … Start here: Run python3 -I -B verify_brickwork_2design.py from the archive root to reproduce all exact counts and integer certificates.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| polytope-sharp-depth-lower-bounds-plaquette-reproduction-1.0.1.zip |  | `74d8e8129b93bd8e20c482cf49958ebaff03745bbd274a5b3c7b630acf11fde5` | [Zenodo](https://zenodo.org/records/25833457/files/polytope-sharp-depth-lower-bounds-plaquette-reproduction-1.0.1.zip?download=1) |
| Jung_2026_polytope-sharp-depth-lower-bounds-plaquette.pdf |  | `d387c3bb3e05fd32365071d261a141955e5bdc6b8f73db74ce6cf20e1c51ca53` | [Zenodo](https://zenodo.org/records/25833457/files/Jung_2026_polytope-sharp-depth-lower-bounds-plaquette.pdf?download=1) |

## Machine check before release

- `Brickwork2Design.lean`: `'Brickwork2Design.thm16_inclusion_exclusion_plaquettes' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_brickwork_2design.c` (-O0, -O3): `T4_R_GE_3_CHECKS=4`
- `verify_brickwork_2design.py` (-ISB, -ISBO): `T4_R_GE_3_CHECKS=4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25833457](https://doi.org/10.5281/zenodo.25833457) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25806477](https://doi.org/10.5281/zenodo.25806477) |

## Cite

```bibtex
@misc{jung25806476,
  author = {Jung, Henry Chan},
  title = {Polytope-Sharp Depth Lower Bounds and Plaquette Dynamics for Brickwork 2-Designs},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25833457}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

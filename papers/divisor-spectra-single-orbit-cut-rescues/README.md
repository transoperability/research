# Divisor Spectra for Single-Orbit Cut Rescues and the Exact Residue-Class Law for One-Vertex Symmetry Breaking

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25677956](https://doi.org/10.5281/zenodo.25677956) · [All versions: 10.5281/zenodo.25404658](https://doi.org/10.5281/zenodo.25404658) · [Zenodo record](https://zenodo.org/records/25677956)

**Keywords:** cut cone, Lorentzian matrix, diagonal congruence, symmetry breaking, divisor spectrum, residue class, balanced cuts, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let M_(p, q)(a, b) (p > q ≥ 2, a, b > 0) be the S_(p) × S_(q)-invariant zero-diagonal symmetric matrix with intra-block entries a (on A, |A| = p) and b (on B, |B| = q) and unit cross-block entries, lying on the Lorentzian boundary ab = (pq)/((p-1)(q-1)). For every coprime pair (p, q), breaking the symmetry of a single vertex in the smaller block B universally realizes M_(p, q)(a, b) inside the diagonally scaled cut cone DCUT_(p + q) = {DCD: D ≻ 0, C ∈ CUT_(p + q)} using at most two balanced cut orbits, whereas breaking the symmetry of a single vertex in the larger block A can fail. Two sharp structural questions remained open: which pairs (p, q) admit a single-orbit one-vertex B-split realization, and what is the exact classification and asymptotic density of coprime pairs admitting a one-vertex A-split realization? We resolve both questions completely. First, for every p > q ≥ 3, M_(p, q)(a, b) admits a single-orbit one-vertex B-split realization C = λT_((r₁, r₂, 0)) ∈ CUT_(p + q) if and only if D^(′)(q, r₂) ∣ p for some r₂ ∈ {1, …, q − 2}, where D'(q,r_2):= (q(q-1)-2r_2)/(((q-2)r_2, q(q-1)-2r_2)). Consequently, every prime p ≥ q(q − 1) − 1 admits no single-orbit B-split rescue and strictly requires two balanced cut orbits, while for fixed q ≥ 3 the single-orbit rescue set is a finite union of arithmetic progressions of rational asymptotic density strictly less than 1. Second, for every coprime pair p > q ≥ 2, a two-orbit (J_(A) ≥ 2) one-vertex A-split realization exists if and only if p mod q ∉ F(q), where F(q) = {1, 2, q − 1} ∩ (ℤ/qℤ)^(×) for odd q, {1, q − 1} for q ≡ 2 (mod 4), and 1,(q)/(2)+1,q-1 for q ≡ 0 (mod 4). Single-orbit (J_(A) = 1) A-split realizations obey p < q²/2 + 2, vanish identically for q = 6 (establishing complete q = 6 impossibility), and produce sporadic finite exceptions inside F(q) such as (p, q) = (50, 17), yielding the exact asymptotic density δ_(A)(q) of coprime A-split feasibility for all q ≥ 2. All theorems, exhaustions, and matrix identities are independently certified in pure rational arithmetic.

Open question. Classification of sporadic J_(A) = 1 exceptions inside F(q). Proposition (in the paper) shows that single-orbit A-split realizations obey p < q²/2 + 2 and exhibits (p, q) = (50, 17) inside F(17). Do infinitely many q admit a sporadic J_(A) = 1 exception with p mod q ∈ F(q), and is (50, 17) the minimal such pair?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_divisor-spectra-single-orbit-cut-rescues.pdf |  | `de481cea79b50d13cecc2c4694c836cce96c3daf319c6afccdf8b86b995d67c7` | [Zenodo](https://zenodo.org/records/25677956/files/Jung_2026_divisor-spectra-single-orbit-cut-rescues.pdf?download=1) |
| divisor-spectra-single-orbit-cut-rescues-reproduction-1.0.2.zip |  | `76103611f8ab317c28f1f6fa21ea684dfc07b443e1a7e3bb66f04266c71dcf5a` | [Zenodo](https://zenodo.org/records/25677956/files/divisor-spectra-single-orbit-cut-rescues-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `orbit-spectrum-residue-law.tex`, `verify_orbit_spectrum.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_orbit_spectrum.py` (-ISB, -ISBO): `thm2_sporadic_50_17_verified=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677956](https://doi.org/10.5281/zenodo.25677956) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25511231](https://doi.org/10.5281/zenodo.25511231) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404659](https://doi.org/10.5281/zenodo.25404659) |

## Cite

```bibtex
@misc{jung25404658,
  author = {Jung, Henry Chan},
  title = {Divisor Spectra for Single-Orbit Cut Rescues and the Exact Residue-Class Law for One-Vertex Symmetry Breaking},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677956}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)

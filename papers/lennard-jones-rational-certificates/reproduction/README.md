# Exact Rational Certificates for Lennard-Jones Clusters

- **Affiliation:** B2AGI · TRANSOPERABILITY
- **Homepages:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT
- **Primary Prior Art:** Xinze Li, *Exact Global Optimality and Uniqueness of Six- and Seven-Particle Lennard-Jones Clusters via Spectral Gram Relaxations*, arXiv:2611.37098v1 (Nov 2026)

## Scope

- **Global optimality ($N = 6, 7$):** Proved over the full configuration spaces $\Omega_6$ and $\Omega_7$ in Xinze Li (`arXiv:2611.37098v1`).
- **Present certificates:**
  - $N = 6$ ($O_h$) and $N = 13$ ($I_h$ vs. $O_h$): exact rational SOS and uniform-scaling shell comparisons (the $N = 13$ result does **not** establish global optimality over $\Omega_{13}$).
  - $N = 5$ ($D_{3h}$) and $N = 7$ ($D_{5h}$): exact $\mathbb{Q}$ and $\mathbb{Q}(\sqrt{5})$ endpoint evaluations and derivative sign-change stationary-point brackets within the physical domain $w > 0$ (bounding the endpoint energies rather than proving an interior minimum lower bound without a derivative bound).
  - Lean 4 (`formal/LennardJonesSpectralGram.lean`): denominator-cleared integer polynomial SOS identities ($N=6, 13$), single-coordinate `List Int` centered Gram trace identity (whose 3-coordinate sum gives the 3D trace identity), and integer tangent lower / Bernstein secant upper support identities.

## Reproduction

1. Verify archive integrity from the unpacked root:
   `sha256sum -c SHA256SUMS`
2. Run the exact rational Python verifier (pure Python 3.9+ standard library):
   `python3 -I -B verification/verify_lennard_jones_spectral_gram.py`
   (and `python3 -I -B -O verification/verify_lennard_jones_spectral_gram.py`)
   Expected final line: `ALL_PASS: valid=82/82 invalid=5/5 audit=OK`
3. Compile and run the independent ISO C99 + UBSan verifier:
   `gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic -fsanitize=undefined verification/verify_lennard_jones_spectral_gram.c -o verify_lj && ./verify_lj`
   Expected output: `C99 UBSan VERIFY: LJ6Oct=31 LJ13Icos=24 GramBernstein=23 | total=78 ALL_PASS`
4. Optional Lean 4 formalization (requires Lean 4 toolchain, not executed in environments without Lean):
   `lean -DwarningAsError=true formal/LennardJonesSpectralGram.lean`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25621080

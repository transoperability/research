# At least 773 one-variable equivalence classes in S3 strict implication

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea, ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (Version 1.0.9).
- `paper/main.tex` — LaTeX source.
- `inputs/s3_si_le8.txt` — 12 one-generated SI $S3_\to$-algebras of orders $\le 8$.
- `proof_files/S3OneVarSeparation.lean` — Lean 4 kernel certificate (unchanged from 1.0.2).
- `verification/mapping_s3_onevar.md` — formal & script verification mapping.
- `verification/verify_s3_onevar_v1.py` — deterministic verifier for $S4_\to=9$, $P=517$, $Q=773$, and fiber decomposition $261 + 256\times\{0,3\}$.
- `verification/verify_order9_exclusion.py` — exhaustive verifier reproducing orders $2..8$ and proving order-9 nonexistence.
- `verification/verify_s3_structure_104.py` — pure-integer verifier for $S4_\to$-class partitions, left-implication spectrum (7), and uniqueness of $B$ over $H_B$.
- `verification/verify_s3_structure_105.py` — pure-integer verifier for minimal non-$S4_\to$ generating sets ($N_8, N_9$), $(A_1)^9\sqcup\{t_9,t_{26}\}$ Boolean-cube decomposition, and right-implication projection.
- `verification/verify_s3_structure_106.py` — pure-integer verifier for the global fiberwise Boolean-cube decomposition ($Q=769+4$, $P=513+4$), isotone fiber dimension on $H_{S4}$, and the monolith-quotient dichotomy ($Q/\mu_{A_7}=765$ vs. $Q_{\setminus k}\cong Q/\mu_k$ for $k\ne A_7$).
- `verification/verify_s3_structure_107.py` — pure-integer verifier for coatom--factor duality ($9$ coatoms in $H_Q$, $8$ in $H_P$), two-minimal covering ($393+764-384=773$), and right-implication image dichotomy ($8$ of size $2^r$, $765$ of size $2^r+1$).
- `verification/verify_s3_structure_108.py` — pure-integer verifier for the full endomorphism monoids ($\lvert\mathrm{End}(Q)\rvert=773$, $\lvert\mathrm{End}(P)\rvert=517$), automorphism rigidity ($\mathrm{Aut}(Q)=\{\mathrm{id}_Q\}$, $\mathrm{Aut}(P)=\{\mathrm{id}_P\}$), and exact implication-depth spectra (bijective through depth $7$, $256$ doubleton splits at depths $8,9,10$).
- `witnesses/s3_n10_si_witness.txt` — 10-element SI witness $B$.
- `witnesses/s3_onevar_witnesses.json` — witness summary metadata.

## Replay

Run from this folder:

- `lean proof_files/S3OneVarSeparation.lean`
- `python3 -I verification/verify_s3_onevar_v1.py`
- `python3 -I verification/verify_order9_exclusion.py`
- `python3 -I -B verification/verify_s3_structure_104.py`
- `python3 -I -B verification/verify_s3_structure_105.py`
- `python3 -I -B verification/verify_s3_structure_106.py`
- `python3 -I -B verification/verify_s3_structure_107.py`
- `python3 -I -B verification/verify_s3_structure_108.py`

Execution times are environment-dependent; expect minutes on a shared VM (especially for `verify_order9_exclusion.py`, `verify_s3_structure_105.py`, and `verify_s3_structure_106.py`).

Concept record: https://doi.org/10.5281/zenodo.24706033
Previous release (1.0.8): https://doi.org/10.5281/zenodo.25625415

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25638007

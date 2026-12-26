# Mapping: `S3OneVarSeparation.lean`, `verify_s3_onevar_v1.py` & `verify_order9_exclusion.py` <-> Kowalski–Slaney (2008)

STATUS: COMPLETE

## Source Definitions (Primary PDF: `Kowalski_Slaney_S3_finite_fragment.pdf`, RML 43, pp. 65–72)
- **§2 (`p. 66`, `p1–p6`):** An $S3_\to$-algebra is $\langle \Sigma, \to, \le \rangle$ with distinguished element $I$ satisfying:
  - `p1`: $a \to b = I \iff a \le b$ (partial order on $\Sigma$),
  - `p2`: $a \to b \le (c \to a) \to (c \to b)$,
  - `p3`: $a \to b \le (b \to c) \to (a \to c)$,
  - `p4`: $a \to (a \to b) \le a \to b$,
  - `p5`: $I \to a \le a$,
  - `p6`: $a \to b \le I$.
- **§3 (`p. 67–68`):** Free 1-generated $S4_\to$-algebra has `9` elements with `81`-entry multiplication table (`1=p, 2=I, ..., 9=8->6`).
- **§5 (`p. 72`):** Direct product of 1-generated SI $S3_\to$-algebras up to order `8` gives subalgebra size **`517`**.

## Formal Symbol Mapping (`proof_files/S3OneVarSeparation.lean`, unchanged from 1.0.2)
1. `ks_s4_9x9_valid`:
   - Verifies all 81 entries of `ksS4Remapped` (`0=I`, `1=g`) satisfy `p1–p6`, `1`-generation, and $a \le I$ (`S4` axiom `a7`), zero axioms (`[]`).
2. `si_le8_12_all_valid`:
   - Certifies all `12` canonical 1-generated SI $S3_\to$-algebras of orders `2..8` (`1, 2, 4, 1, 2, 1, 1`) satisfy `checkP1ToP6`, `isOneGen`, and `monolithCheck`, zero axioms (`[]`).
3. `cand10_valid_si_and_not_s4`:
   - Certifies the new `10`-element Cluster-DAG Kripke algebra `cand10Table` satisfies `checkP1ToP6 10`, `isOneGen 10`, `monolithCheck 10 cand10Table 0 3` (subdirect irreducibility), and `1 -> 0 = 3 != 0` ($g \not\le I$), zero axioms (`[]`).
4. `le8_terms_collapse` & `cand10_terms_separate`:
   - Explicitly evaluates `Term.imp t80 t3` vs `t170` (`termLhs` vs `termRhs`): identical across all `12` order-`<=8` algebras (`517`-element baseline), yet separates cleanly in `cand10Table` (`0 != 3`), proving unconditionally `|F_1(S3->)| > 517`, zero axioms (`[]`).

## Standalone Verification Mapping
- `verification/verify_s3_onevar_v1.py`: Independently verifies `S4-> = 9` (`81` entries), `517` closure of `inputs/s3_si_le8.txt`, `cand10` separation, the exact `13`-factor subalgebra closure **`773`** (`7` distinct `g -> x` values), and the exact fiber decomposition of $\pi\colon Q \to P$ (`261` singletons + `256` doubletons, each with $B$-pair `(0, 3)`).
- `verification/verify_order9_exclusion.py`: Independently enumerates all `2,045` non-isomorphic posets of order $\le 8$ with top $0$ (`1,1,2,5,16,63,318,2045`) and all `4,128` Hilbert algebras at $m=8$, reproduces all `8` non-$S4_\to$ factors in `inputs/s3_si_le8.txt` (plus one $3$-element $I<g$ algebra that leaves `517` and `773` unchanged), and exhaustively proves **0** non-$S4_\to$ 1-generated SI $S3_\to$-algebras of order `9`.

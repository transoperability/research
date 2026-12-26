# Changelog

## 1.0.9 — 2026-12-25
- Renamed the `verify_s3_onevar_v1.py` stdout field `order9_si=0` to `order9_si_stored=0` to distinguish the stored JSON check from the exhaustive enumeration in `verify_order9_exclusion.py`, and added one built-in negative control to each script (`neg_ctrl=1/1`).
- Restricted the $S4_\to$ sentence in Theorem (Order-nine exclusion) and the 1.0.3 changelog entry strictly to order $9$ ($F_1(S4_\to)$ is subdirectly reducible).
- Changed the Lean~4 kernel statements in the abstract and Section~3 proof sketch to past tense matching the preserved version~1.0.2 certificate.
- Updated page-1 prior-version lineage (adding 1.0.7 `25548491` and 1.0.8 `25625415`), dual `.com`/`.org` links, topical `pdfkeywords`, and deduplicated the README DOI line.
- Added the reverse implication line in Theorem (Exact left-implication spectrum), the monolith-quotient isomorphism justification for $B/\{0,3\}\cong F_1(S4_\to)$, the "twelve encoded smaller factors" qualifier, fixed the coatom proof phrasing, compressed the abstract, promoted the Chagrov/Byrd--Henry model relation to open questions, and noted environment-dependent execution times in `README.md` and `RUN_RECORD.md`.

## 1.0.8 — 2026-12-17
- Added Theorem (`Endomorphism monoid and automorphism rigidity of Q and P`) in Section 4: proved that every element `x` of `A in {Q, P}` determines a unique endomorphism `phi_x` with `phi_x(g_A) = x` (`|End(Q)| = 773`, `|End(P)| = 517`), where `phi_{g_A} = id_A`, `phi_{I_A}` is the constant top map, and every `x in H_A` induces a rank-`2` Boolean projection `A -> A_1 -> {I_A, x}`, yielding `Aut(Q) = {id_Q}` and `Aut(P) = {id_P}`.
- Added Proposition (`Exact implication-depth spectrum and depth-eight separation threshold`) in Section 4: computed the exact implication-depth layer spectra for `P` (`1,1,2,3,7,20,34,80,176,169,24`) and `Q` (`1,1,2,3,7,20,34,80,200,301,124`), proving `pi: Q -> P` is bijective through depth `7` (`148` elements) and splits its `256` doubleton fibers at depths `8`, `9`, and `10` (`24 + 132 + 100 = 256`).
- Added pure-integer verifier `verification/verify_s3_structure_108.py` (AST purity `0/0/0`, byte-identical `-I -B` / `-I -B -O` outputs, two negative controls) and Appendix A.8 replay record.

### 1.0.8 (verification script portability patch, 2026-12-25)
- Removed `import runpy` and `runpy.run_path(...)` from `verification/verify_s3_structure_105.py`, `verify_s3_structure_106.py`, `verify_s3_structure_107.py`, and `verify_s3_structure_108.py` by inlining the shared pure-integer helpers (`load_tables`, `verify_s3_algebra`, `generated_product`, `tables_iso_with_g`) from `verify_s3_structure_104.py` directly into each script.
- Re-verified all 7 Python verification scripts under both `python3 -I -B` and `python3 -I -B -O` with byte-identical outputs against `1.0.8`.
- `paper/main.pdf`, `paper/main.tex`, `inputs/`, `witnesses/`, and `proof_files/` are byte-identical to `1.0.8`.

## 1.0.7 — 2026-12-16
- Added Theorem (`Coatom--factor duality, two-minimal covering, and right-implication image dichotomy`) in Section 4: proved that the coatoms of the Hilbert subreducts `H_Q = Q \ {I_Q, g_Q}` and `H_P = P \ {I_P, g_P}` are precisely the `9` and `8` single-coordinate monolith atoms `e_j` (`j in N_9` and `N_8`), that `Q` and `P` are covered by the principal upsets of exactly two minimal elements (`393 + 764 - 384 = 773` and `265 + 508 - 256 = 517`) with all coatoms in their intersection, and that every right-implication image `{x -> a : x in Q}` has cardinality `2^r` (`8` elements, peaking at `512 = |C_9|`) or `2^r + 1` (`765` elements).
- Added pure-integer verifier `verification/verify_s3_structure_107.py` (AST purity `0/0/0`, byte-identical `-I -B` / `-I -B -O` outputs, two negative controls) and Appendix A.7 replay record.

## 1.0.6 — 2026-12-16
- Added Theorem (`Complete fiberwise Boolean-cube decomposition of Q and P`) in Section 4: proved that globally all nine `S4->`-fibers of `Q` are full Boolean products except for the four `A_7`-monolith exceptions `{t_9, t_26, t_14, t_39}` (`Q = Q_cube \sqcup {t_9, t_26, t_14, t_39}` with `769 + 4 = 773`, and `P = P_cube \sqcup {t_9, t_26, t_14, t_39}` with `513 + 4 = 517`), and that the varying-coordinate map `s -> V(s)` is isotone on the `8`-element Hilbert subreduct `H_S4 = F_1(S4->) \ {g_S4}` (while failing on `F_1(S4->)` at `pi_S4(t_2) <= g_S4`).
- Added Proposition (`Monolith-quotient dichotomy and the A_7-monolith`) in Section 4: proved that collapsing the monolith `mu_k` gives `|Q/mu_k| = 773` for `k in {A_3, A_6, A_9}`, gives `Q/mu_k ~= Q_{\ k}` for all eight `k in N_9 \ {A_7}` (`387, 393, 405, 445, 405, 485, 453, 517`), and uniquely for `k = A_7` produces the `3`-element `I < g` quotient `A_7/{0,2}` reducing `Q` by `8` elements to `|Q/mu_A7| = 765` (with pure power-of-two fibers `1,2,2,8,16,32,64,128,512`) and `P` to `|P/mu_A7| = 509`, whereas deleting `A_7` drops `|Q|` to `385`.
- Added pure-integer verifier `verification/verify_s3_structure_106.py` (AST purity `0/0/0`, byte-identical `-I -B` / `-I -B -O` outputs, two negative controls).

## 1.0.5 — 2026-12-16
- Added Proposition (`Minimal non-S4-> generating sets for P and Q`) in Section 4: proved that the four `S4->`-factors `A_1, A_3, A_6, A_9` are jointly redundant (via `A_8/{0,2} ~= A_6`, `A_11/{0,2} ~= A_9`, and `|A_6 x A_9| = 9`) and that the remaining `N_8` (for `P`, `517` elements) and `N_9` (for `Q`, `773` elements) are strictly irredundant with exact single-factor deletion counts.
- Added Theorem (`Boolean-cube decomposition of I_S4(P) and I_S4(Q)`) in Section 4: proved `I_S4(Q) = C_9 \sqcup {t_9, t_26}` where `C_9 ~= (A_1)^9` is a `512`-element Boolean implication subalgebra, explaining why `\pi: Q -> P` has `2^8 = 256` doubleton fibers and `t_9, t_26` as sole singletons in `I_S4(P)`, and proved that the `16`-element right-implication image `x -> g_Q` projects bijectively onto `P`.
- Added pure-integer verifier `verification/verify_s3_structure_105.py` (AST purity `0/0/0`, byte-identical `-I -B` / `-I -B -O` outputs, two negative controls) and added Page 1 `B2AGI, Transoperability, Theory of Transoperability, ToT` keywords and official URLs in `paper/main.tex`.

## 1.0.4 — 2026-12-15
- Added Proposition (`S4->`-class partition of `P` and `Q`) in Section 4: the nine `S4->`-classes have exact sizes `(1,4,4,8,18,32,64,128,258)` in `P` and `(1,4,4,8,18,32,64,128,514)` in `Q`, explaining via `B/{0,3} ~= F_1(S4->)` why all `256` doubleton fibers lie over `I_S4(P)` and identifying the two singleton `B=0` fibers in `I_S4(P)` at indices `9` and `26`.
- Added Theorem (Exact left-implication spectrum and maximality of `[p]`) in Section 5: proved that `x -> ([p] -> x)` takes *exactly* seven values in `F_1(S3->)` itself (combining `Q` with Kowalski and Slaney's transfer lemma) and that `[p] <= x` iff `x = [p]`, making `[p]` maximal and the unique element not below `I`.
- Added Proposition (Uniqueness of `B` over its Hilbert subreduct) in Section 5: exhaustive backtracking over `H_B = B \ {1}` shows `B` is the unique one-generated subdirectly irreducible `S3->`-extension with `g not<= I`.
- Added pure-integer verifier `verification/verify_s3_structure_104.py` (with two negative controls, AST purity `0/0/0`, and byte-identical `-I -B` / `-I -B -O` outputs) and removed `\hbadness=10000\vbadness=10000` from `paper/main.tex` (`LATEX_CLEAN_0`, 15 pages).

## 1.0.3 — 2026-12-14
- Replaced `assert` checks and `/` path-joining operators in `verification/verify_s3_onevar_v1.py` and `verification/verify_order9_exclusion.py` with explicit `RuntimeError` checks (`require`) and `.joinpath(...)`, and removed wall-clock timing from `verify_order9_exclusion.py` stdout so `-I -B` and `-I -B -O` produce byte-identical output.
- Added `hidelinks` and `Theory of Transoperability, ToT` keywords in `paper/main.tex` metadata.

## 1.0.3 — 2026-12-13
- Added Proposition (Fiber decomposition) in Section 4: under the canonical projection $\pi\colon Q \to P$, the $517$ elements of $P$ partition into $261$ singleton fibers and $256$ two-element fibers, every one of which has $B$-coordinate pair $\{0,3\}$ (the monolith of $B$). Extended `verification/verify_s3_onevar_v1.py` to verify this decomposition deterministically.
- Added Theorem (Order-nine exclusion) in Section 5: proved analytically that $F_1(S4_\to)$ is subdirectly reducible, so no one-generated subdirectly irreducible $S4_\to$-algebra has order $9$, and added `verification/verify_order9_exclusion.py` to exhaustively verify that none of the $4{,}128$ Hilbert algebras over the $2{,}045$ non-isomorphic posets of order $8$ with a top element admits a one-generated subdirectly irreducible $S3_\to$-extension by $g \not\le I$ (while reproducing all $8$ non-$S4_\to$ factors in `inputs/s3_si_le8.txt` and noting one additional $3$-element algebra with $I < g$ whose adjunction leaves $|P|=517$ and $|Q|=773$ unchanged). Moved the order-nine census out of the unverified-computations appendix into verified replay.
- Updated PDF metadata (`pdftitle`, `pdfauthor`, `pdfkeywords`), author affiliation, and dual Zenodo concept/prior-version links; added `\IfFileExists{xurl.sty}` fallback so `main.tex` compiles cleanly with zero warnings under standard TeX Live.

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-12-04
- Two repairs. (1) Removed a dead DOI link on `[Chagrov]`. (2) Fixed the third printed replay block in the appendix. No claim, number, proof, checker or witness changed.

# Claim status — four-factor metric dimension

Levels: **[L]** Lean kernel · **[C]** exact certificate checked by an independent checker · **[H]** human-readable proof · **[P]** published theorem cited · **[N]** solver run without a retained proof.

| Claim | Level | Where |
| --- | --- | --- |
| Upper bounds, all 114 cells: the printed question lists are legal and resolve the board | [L] 114 witness theorems `resolvesB … = true` by `decide` (no axioms), and the bridge `witness_resolves` (axioms `propext`, `Quot.sound`): `resolvesB = true` ⇒ every question lies in the box and the answer vector is injective on the box | `lean/FourFactorWitnesses.lean`, `lean/FourFactorFormal.lean` (`resolvesB_sound`), `lean/FourFactorBridge.lean` |
| Two-factor projection bound used in Section 3 (sub-product lock) | [L] `subLock_left`, `subLock_right`; [P] Cáceres et al. 2007 | `lean/FourFactorFormal.lean` |
| Lemma on three-wise separation ⇔ the four three-factor projections | [L] `separating3_iff_projections` | `lean/FourFactorFormal.lean` |
| f(3,3,4,5) = 6 | [H] theorem in §4 with case table; [C] `code/verify_3345.py` and `code/verify_3345_columns.cpp` | paper §4 |
| f(3,3,3,6) ≥ 6 | [C] direct exhaustive check `code/verify_3336.cpp` (no solver; normalisation stated in the file) and encoded UNSAT at budget 5 (archived verification record) | `code/` |
| Lower bounds, 12 retained pairs (five of the seven new lower bounds, seven replays of established bounds) | [C] DRAT proofs checked by drat-trim (`drat/retained.json`) | companion proof files |
| Lower bounds, the other 102 cells | [C-archived] archived drat-trim acceptance logs with input hashes; the proof bytes are not retained and can be regenerated (`drat/REGENERATE.md`) — a lower grade than the 12 retained proofs | `drat/*_archived.jsonl` |
| (4,4,4,4) and (5,5,5,5) | [C] encoded UNSAT with retained DRAT + [H] the symmetry-breaking clauses, justified by hand (paper §2, last paragraph before "Three regimes"); (4,4,4,4) = 7 is also [P] Bailey 2015 Table 11; the 3-separation impossibility for (5,5,5,5) is [N], a solver run without a proof file | paper |
| f(4,4,5,7) ≥ 8 | [C] retained full-resolution DRAT. The included `verify.py remark8` independently exhausts the smaller 3-separation problem using the two-factor criterion of Cáceres et al. | paper Remark 8, `code/verify_4457_shapes.py` and `code/verify_4457_gluing.py` |
| Appendix C, 30 cells | [C] upper bounds rechecked directly by `quick`. [C-archived] lower-bound acceptance records with CNF digests. Original proof bytes removed after checking. | `data/appendix_c_replays.jsonl` |
| 39/67/8 partition into three regimes | [C] recomputed by `verify.py quick` | paper §3 |

**Link from CNF to the mathematical claim** (lower bounds): the encoding argument of the paper and `code/encoder.py`; not formalised.
**Source scope.** Cáceres et al. 2007, Theorem 5.3 and Corollary 3.2 give the product and projection bounds. Lemma 6.2 gives the rectangular projection test used in §4. Gledel–Jäger arXiv v1, §9 lists (5,5,8) with an exhaustive search that attains the upper bound of 9.
**Published bounds.** Cáceres Lemma 5.2 (p. 427) with the three-factor values gives (2,2,5,8) = 8, (2,3,5,8) = 8 and (2,2,6,10) = 10; with Theorem 5.3 and Bailey's f(4,4,4,4) = 7, 29 of the 114 values follow from published results. Goddard 2003 pages: 47 (2003) 225–236.

**Finite checks.** Cáceres et al., Theorem 5.3 covers 25 of the 39 cells with f = d−1: (2,2,2,9–11), (2,2,3,9–11), (2,2,4,9–11), (2,2,5,9–11), (2,2,6,11), (2,3,3,7–11), (2,3,4,9–11), (2,3,5,9–10), (2,4,4,9), (3,3,3,9). The appendix records give an independently checked witness and a DRAT verdict for each of 30 cells. For f(3,3,4,5) = 6, the recomputation checks 2,760 resolving sets (360/240/720/1,440 by shape), 164 colour partitions, eight surviving pairings with collisions and the 71 printed collision rows.
**Literature scope.** Jiang–Polyanskii 2019 treats powers of one fixed graph. The comparison with Kratica et al. 2009 is limited to the abstract.

# Claim status — K(10,1) ≥ 108

Levels: **[L]** Lean kernel (Mathlib) · **[C]** exact certificate with its verification path specified below · **[H]** human-readable proof · **[P]** published theorem cited.

| Claim | Level | Where |
| --- | --- | --- |
| **Main theorem in Lean:** A(9,3) ≤ 40 ∧ exclusion of the 154 cells ⇒ every radius-one binary covering code of length 10 has at least 108 words | [L] `Warp.K10.statement108_final`, no `sorry`; axioms `propext`, `Classical.choice`, `Quot.sound`. Statement uses Mathlib's `hammingDist` | `lean/Warp/K10/Final.lean` |
| Link 1: a covering with ≤ 107 words gives one with exactly 107 | [L] `padding` | `Assembly.lean` |
| Smaller half has ≤ 53 words; Corollary 6 (154 cells) | [L] `cc_le`, `cells_of_cut` | `Assembly.lean` |
| Proposition 4(i): 8c + u ≥ 432 | [L] `row_i` (deletion argument), from A(9,3) ≤ 40 via the isometry of a half with F₂⁹ (`litA93half_of_litA93`) | `Rows.lean`, `Main.lean` |
| A(9,3) = 40 | [P] Best 1980 — hypothesis `LitA93` of the main theorem | paper |
| Proposition 4(ii)–(vi) | [H] hand proofs; (ii) uses K(9,1) ≥ 62 [P] Östergård–Blass 2001 | paper §3 |
| Theorem 5 (global cut) and Lemma 3 (half reduction) | [L] `globalCut`, `halfReduction`; [H] paper §3–§4 | `lean/Warp/K10/GlobalCut.lean` |
| Section 5: exclusion of the 154 cells | [H] packing lemmas, short exclusions and justified transfers. [C] exact certificates with recorded closure and replay paths. The 304, 131 and 14 shard groups have different dependencies, listed below. This is the separate input `CellsExcludedStmt` of the Lean theorem. | [Cell routes](evidence/cells.tsv), [proof notes](evidence/packing-and-profiles.md), and [detached inventory](evidence/COMPANION.md) |
| Embedded 231 direct bounds in the 14-shard group | [L] inequality soundness. Compiled `native_decide` evaluation and ordinary integer checks of the records. Two non-producer checks were prepared together; the identification with catalogue entries is outside Lean. | `lean/Warp/K10/MipDirect.lean`, `lean/Warp/K10/MipAll/MipCerts.lean`, [recomputed bounds](evidence/bound-replay.tsv) |
| 50/57 parity-class exclusion | [H] reanchoring and shell reduction. [C] 37 integer contradiction leaves; exact branching coverage and row generation checked. | [50/57 proof and replay](evidence/parity-50-57/README.md) |
| Theorem 2: coverings with three independent translation symmetries have ≥ 128 words, and 128 is attained | [L] quotient reduction, assembly and the upper witness H₇ × F₂³; 79 classes with archived DRAT verdicts; one class [H] + [L] | paper §7 (Lean files of Theorem 2 are in the companion) |

**Verification groups.** For 304 shards the checks use separate implementations with no shared file. For 131 they share an extra-row generator, whose reimplementation was compared on 9,958 leaves. For the 14 shards whose intervals contain 21, two implementations verify the LP bounds with μ₉(21) = 2. The 231 direct records use the checks described above. For each of the 25 procedure-based cell closures, one program performs four bookkeeping checks. Largest catalogue layers have a second enumeration and some enumerations share a canonical-form library. The complete dependency chain needs the detached evidence.

**Literature.** Kéri’s binary table (21 November 2011, p. 1) gives the previous interval 107–120. Best’s preprint, Theorem 2, gives A(10,4)=40. Appending a parity bit and puncturing show A(9,3)=A(10,4). The manuscript cites the published lower bound on K(9,1) and the sources of the catalogues. The survey reports what was found in the sources examined.

**Disclosure.** The manuscript contains a “Use of AI tools” paragraph.

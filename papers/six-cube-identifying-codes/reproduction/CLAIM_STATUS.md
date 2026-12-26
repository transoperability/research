# Claim status — local identifying and locating-dominating codes in Q6

Verification levels: **[L]** Lean kernel · **[C]** exact certificate checked by an independent checker · **[H]** human-readable proof in the manuscript · **[P]** published theorem cited.
No claim below is a Lean proof of a full theorem: the Lean files check concrete witnesses.

| Claim | Level | Where |
| --- | --- | --- |
| Theorem 1: M^L(6) ≤ 14 (explicit 14-word code) | [L] Boolean covering and separation predicates of the code, `decide`, axioms `[propext]`; also [C] Python | `lean/LocalIdentifying.lean`, `check_witnesses.py` |
| Theorem 1: M^L(6) ≥ 14 | [H] component-share argument + finite checks (23 paths at size 12, 8 rows across Tables 1–2 at size 13) by Python; [C] DRAT refutation at budget 13 with the single unit x0 = 1 (no case analysis); older alternate route [C] two VeriPB 2.3.0 refutations | Section 3; `verification/verify_12.py`, `verify_13.py`; `certificates/lid13-anchored.*`; `certificates/pb/` |
| Theorem 1: M^LD(6) ≤ 16 (explicit 16-word code) | [L] + [C] | `lean/LocatingDominating.lean`, `check_witnesses.py` |
| Theorem 1: M^LD(6) ≥ 16 (lower bound published, not new) | [P] Honkala–Laihonen–Ranto 2004, Theorem 15; second route [C] DRAT refutation at budget 15 with x0 = 1 | `certificates/ld15-anchored.*` |
| Theorem 2: no isolated codeword in a minimum local identifying code | [C] DRAT, drat-trim `s VERIFIED` | `certificates/lid14-isolated.*` |
| Section 7: predictions recorded before the computation (value 14, no isolated codeword) | provenance only, not evidence — internal hash `a96e6c4a…`, see `provenance/PREDICTIONS.md` | `provenance/` |
| Theorem 2: every minimum locating-dominating code is independent | [C] DRAT, drat-trim `s VERIFIED` (companion proof) | `certificates/ld16-edge.*` |
| Cover extension example (optimal 12-word cover → optimal 14-word code) | [L] + [C] | `lean/CoverExtension.lean` |

**Encodings.** The CNF and OPB inputs are rebuilt from Hamming distances and compared row for row by `replay.py encoding` (Python standard library only). The link from "the formula is unsatisfiable" to the mathematical statement rests on that encoding audit and on the symmetry argument stated in the manuscript.

**Theorem 2 has no human-readable proof.** It rests on the two DRAT certificates and the encoding audit.

**Prior work.** Earlier bounds in the journal literature: M^L(6) between 12 and 15 (Herva–Laihonen–Lehtilä 2024, Table 1 and Proposition 2.9), M^LD(6) between 16 and 18 (Honkala–Laihonen–Ranto 2004, Theorems 13 and 15). For M^L(6), the 11 October 2026 GPT-6 Astra research project manuscript (`05-local-identifying-q6/paper/main.pdf`) established M^L(6) = 14 via 3-path normalization, a 61,970-step RUP/LRAT certificate, and a Lean 4 formalization, predating our 22 November 2026 prediction record and 27 November 2026 Zenodo v1.0.0 release. The 13 October 2026 Exact Hypercube Codes Project draft (`12-local-identifying-q7/paper/q7-local-identifying-draft.pdf`) studies Q7 (M^L(7) = 24) rather than Q6. Junnila–Laihonen–Lehtilä (2022) improve the locating-dominating lower bound only for n ≥ 10. Duong (Zenodo, 18 November 2026) treats the eight-cube and states no six-cube value.

**Not in this package.** The DRAT proof for the forced edge at budget 16 (120 MB compressed) is the companion file `ld16-edge.drat.xz` published with version 1.0.3 (https://doi.org/10.5281/zenodo.25141118), matched by SHA-256. The use of AI tools is stated in the paper.

[H] Section 4. Every minimum locating-dominating code in the six-cube has eight words of each parity. The proof counts opposite corners of squares.

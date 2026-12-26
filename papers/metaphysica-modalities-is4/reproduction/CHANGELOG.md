# Changelog

## 1.0.4 — December 2026
- Post-release review revision of version 1.0.3 (`doi:10.5281/zenodo.25551271`).
- Abstract, Section 1, Section 2, Theorem 1, and Appendix A.1: removed the erroneous reference to nonexistent Lean soundness declarations (`cs4_sound`, `is4_sound`, `gs4c_sound`; `MetaphysicaModalities.lean` contains `stepOk_sound_*` and `traceOk_sound_*` for rewriting steps/traces) and upgraded the provable-equivalence status of `IS4` (`24`) and crisp `GS4` (`35`) from conditional lower bounds to exact counts by citing the published soundness and strong completeness theorems of Pacheco (arXiv:2609.00736v1, Theorem 3), Aguilera--Fernandez-Duque--Pacheco (arXiv:2604.23234v1, Theorem 5.6 and Lemma 5.4), and Balbiani--Dieguez--Fernandez-Duque--McLean (arXiv:2403.00201v3, Corollary 1 and strong completeness), together with an explicit item-by-item frame-correspondence verification.
- Section 2: made explicit that the relational frame conditions are cumulative (`CS4`: BC; `IS4`: BC + FC; `GS4`: BC + FC + LL; `GS4^c`: BC + FC + LL + DC) and noted an explicit three-world forward-confluent infallible model without BC where `BN != ND`.
- Section 3 and Section 4: completed the proof-sketch steps for `DNNS <= NNDS` (explicit infallibility and classical-logic step to `w in NNDS`) and for the equivalence of Definition 3's modal clauses with direct modal-successor quantification on upsets under DC (`Box`) and FC (`Diamond`).
- Section 3.1 (Proposition 2, Example 1) and Appendix A.2: spelled out all 9 explicit merges in the `{neg, Box}` collapse from `31` to `22` (`NNBN = BN` across 8 pairs plus `BNNB = NNB`), and clarified that Example 1 is minimal among infallible `CS4` models (two worlds suffice if fallible worlds are allowed).
- Bibliography, Acknowledgements, and metadata: added Fischer Servi (1977, 1984), Balbiani--Dieguez--Fernandez-Duque--McLean (2024/2026), and Aguilera--Fernandez-Duque--Pacheco (2026); added Lewis--Langford/Becker/Feys context for Parry (1939); noted concept DOI `10.5281/zenodo.24704836` in `CITATION.cff` and page-1 header.
- Archive hygiene: unified manifest filename as `SHA256SUMS.txt` everywhere; guarded `check_meta_witnesses_v3.py` main block under `if __name__ == "__main__":` so `check_lemma15_counterexample.py` prints only its single verification line; clarified that external records (`inputs/*`, standalone Lean `C3` source) are not bundled in the reproduction archive and marked `v1`/`v2` scripts and mapping files as archived historical versions.

## 1.0.3 — December 2026
- Post-release review revision of version 1.0.2 (`doi:10.5281/zenodo.25534393`).
- Abstract, Section 2, and Theorem 1: stated explicitly that the `IS4` and crisp `GS4` modality counts hold over the birelational classes of Pacheco's Definition 5 that also validate `N_Diamond` (`not Diamond bot`, equivalently their infallible models), and noted that `Box not = not Diamond` fails without it.
- Abstract, Section 3.1 (Proposition 2), and Appendix A.2: reported both general (possibly fallible) `CS4` (`27` classes at length `<= 3`) and infallible `CS4` (`25` classes at length `<= 3`, where `DNB = NB` and `BND = BN`), added the complete semantic proof of Proposition 2's lower and upper bounds, clarified that the `n <= 3` exhaustive enumeration verifies the lower bounds while Proposition 2 proves the upper bounds, and extended `verification/verify_first_split_cs4_is4_gs4c.py` with the 2-world fallible `CS4` witness and a `--negative` fail-closed mode (exit code `2`).
- Section 5: corrected the proof sketch for the layer invariant in Pacheco's Lemma 8 to state the exact forcing behavior on layer `n + 1` (below `b_{n+1}^{{n}}`) and on layers `i != n + 1` (below `b_i^{emptyset}`).
- Aligned version 1.0.3 page-1 metadata, `CITATION.cff`, keywords, `README.md`, `RUN_RECORD.md`, and `SHA256SUMS.txt`.

## 1.0.2 — 2026-12-16
- Added Subsection `First word pairs separating the three logics` (`\label{sec:first-split}`), Proposition `\ref{prop:first-split}`, and Examples `\ref{ex:first-split-bn-nd}`--`\ref{ex:first-split-dnn-nnd}` identifying the earliest word-length splits across CS4, IS4, and crisp GS4.
- Added standalone pure-integer verifier `verification/verify_first_split_cs4_is4_gs4c.py` (dual-mode `-I -B`, `-I -B -O`, and `-I -S -B`, zero floats/assertions/divisions).
- Retired obsolete third-party-solver (`ortools`) exploratory search scripts under `verification/scripts/` and `__pycache__` bytecode files so every executable script in the release archive runs using only the Python 3 standard library (`Python >= 3.9`).
- Aligned author metadata and homepages in `paper/main.tex` and `CITATION.cff`.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.

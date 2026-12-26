# Universal All-n Canalizing (n-2)-Observability for Asynchronous Boolean GRNs (1.0.5)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
URLs: https://www.transoperability.com/ · https://www.transoperability.org/
Keywords: Boolean gene regulatory networks, asynchronous dynamics, canalization, observability, hypercube cuts, Lean 4

## Contents
- `main.pdf`: compiled A4 paper (byte-identical to standalone PDF `universal-all-n-canalizing-n-2-1.0.5.pdf`).
- `main.tex`: complete LaTeX source (`pdflatex`, 3 passes, `[expansion=false]{microtype}`).
- `AllNCanalizingObservabilityAddendum.lean`: pure `Init` Lean 4 source (993 lines; SHA-256 `833fb40c07cc36591461077ef284756ae9ea045580f5abfb68d99491dfc74b14`). Repaired in v1.0.5 to enforce `p ≠ q` in `AliasedNMinus2` and in `self_canalizing_trap_impossible` (16/16 `halias` call sites statically audited). **Note:** no Lean 4 toolchain was present in the packaging environment, so re-compilation and `#print axioms` output remain pending locally.
- `verify_all_n_canalizing_observability_addendum.py`: stdlib-only dual-mode Python verifier (457 lines; SHA-256 `c519189a46628613ded2b41f8441fce91ee82402a20c36d623715db4b20789ef`). Inspects the restricted 291-pair Q5 subfamily, 2,032 selected Q6 cut configurations, sharpness witnesses (including F_maj4 zero nontrivial trap spaces and both directed 8-cycles), and `--negative` mutation controls.
- `CHANGELOG.md`: version history.
- `RUN_RECORD.md`: verification commands, environment, and checksums.
- `CITATION.cff`: citation metadata.
- `SHA256SUMS`: SHA-256 digests for all packaged files.

## Version 1.0.5 Summary (post-release review)
- Repaired `AliasedNMinus2` in `AllNCanalizingObservabilityAddendum.lean` to require `p ≠ q`, repaired the two trap-case `halias.1 p p` calls to use distinct `p ≠ q` both `≠ i`, and updated all 15 remaining call sites with explicit distinctness proofs.
- Disclosed honestly that Lean 4 re-compilation was not performed in the packaging environment (no `lean` binary / `lean-toolchain` present).
- Downgraded the external 341,022/816/0 Q5 counts to reported (not replayed by the bundled script) and updated the verifier docstring accordingly.
- Added exact `F_maj4` checks for zero nontrivial trap spaces and both directed 8-cycles (`[3,7,6,4,12,8,9,11]` and `[0,1,5,13,15,14,10,2]`).
- Repaired bibliography (`richard2019` and `richard2022preprint` split without Comet, `paul2020`, `thomas1981` DOI, added `kauffman2004` PNAS 101(49):17102–17107).
- Added the 1-line Q6 cut construction rule, clarified Case 2 lift and Case 3 Lean lemma correspondence, removed branding keywords, and updated page-1 URLs to `.com` and `.org`.

## Quick Replay
```bash
python3 -I -B verify_all_n_canalizing_observability_addendum.py
python3 -I -B -O verify_all_n_canalizing_observability_addendum.py
python3 -I -B verify_all_n_canalizing_observability_addendum.py --negative
sha256sum -c SHA256SUMS
# Optional if Lean 4 is installed locally:
lean -DwarningAsError=true AllNCanalizingObservabilityAddendum.lean
```

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI: https://doi.org/10.5281/zenodo.25406484
Previous public version DOI: https://doi.org/10.5281/zenodo.25557035

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25613391

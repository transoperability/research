# Run record — version 1.0.7, 26 December 2026

Delta revision `anthropos-ahg-avg-eq-core-1.0.7.zip` (post-release review update from version 1.0.6, `doi:10.5281/zenodo.25638731`).

- Python verifiers (`verify_ahg_avg_eq_core.py`, `verify_all_cycles_strict_core.py`, `verify_2regular_and_chorded_20261214.py`), `proof_files/AhgAvgEqCycles.lean`, `witnesses/ahg_avg_eq_witnesses.json`, and `raw/n8_12346_witnesses.txt.xz` are **byte-identical** to v1.0.6 and were **not re-executed** in this delta round (prior passes preserved).
- `pdflatex` (3 passes) compiled cleanly with 0 errors, 0 warnings, and 0 overfull hboxes.
- `SHA256SUMS` regenerated for all archive files.
- Concept DOI: https://doi.org/10.5281/zenodo.24763403
- Previous version (v1.0.6): https://doi.org/10.5281/zenodo.25638731

# Run record — version 1.0.6, 24 December 2026

Delta revision `anthropos-ahg-avg-eq-core-1.0.6.zip` (post-release review update from version 1.0.5, `doi:10.5281/zenodo.25549259`).

- Python verifiers (`verify_ahg_avg_eq_core.py`, `verify_all_cycles_strict_core.py`, `verify_2regular_and_chorded_20261214.py`), `proof_files/AhgAvgEqCycles.lean`, `witnesses/ahg_avg_eq_witnesses.json`, and `raw/n8_12346_witnesses.txt.xz` are **byte-identical** to v1.0.5 and were **not re-executed** in this delta round (prior v1.0.5 Python passes preserved).
- `pdflatex` (3 passes) compiled cleanly with 0 errors, 0 warnings, and 0 overfull hboxes.
- `SHA256SUMS` regenerated and verified for all archive files.
- Concept DOI: https://doi.org/10.5281/zenodo.24763403
- Previous version (v1.0.5): https://doi.org/10.5281/zenodo.25549259

# Run record — version 1.0.5, 23 December 2026

Clean-room build of `anthropos-ahg-avg-eq-core-1.0.5.zip` (post-release review update from version 1.0.4, `doi:10.5281/zenodo.25538548`).

| Step | Result | Last line / Notes |
| --- | --- | --- |
| `shasum -a 256 -c SHA256SUMS` | PASS | 14/14 OK (regenerated for 1.0.5) |
| `proof_files/AhgAvgEqCycles.lean` | NOT RE-RUN IN SANDBOX | Unchanged from 1.0.0/1.0.2/1.0.4 (`lean` binary absent in sandbox; prior 4.35.0 PASS preserved) |
| `verification/verify_ahg_avg_eq_core.py` | UNCHANGED FROM 1.0.4 | AST clean (`0/0/0/0`); prior 1.0.4 PASS preserved (full 12,346-graph replay unchanged) |
| `python3 -I -B verification/verify_all_cycles_strict_core.py` | PASS | `ALL_CYCLES_STRICT_CORE_VERIFIED sym_checks=14 exhaustive_small=10 connected_n11_40=30 negative_controls=4/4` (AST `0/0/0/0`) |
| `python3 -I -B verification/verify_2regular_and_chorded_20261214.py` | PASS | `TWO_REGULAR_CHORDED_PASS comp_checks=728 c10_k1_sc=0 c10_k1_oc=6 c10_k1_oc_masks=16 chorded_witnesses=7/7 negative_controls=3/3` (`-I -B` vs `-I -B -O` `DIFF=0`, AST `0/0/0/0`) |
| `pdflatex` (3 passes) `paper/main.tex` | PASS | 0 warnings, 0 Overfull hbox, 12 pages, 359,587 bytes |

## Post-release review correction

- `C_{10} ⊔ K_1` (order 11): deduplicated ordinary-core count from 16 blocking-free edge masks to **6 distinct partitions** (`{V(C_{10}), {v}}` and the five two-`P_5` splits with `{v}` kept alone).
- Previous version (v1.0.4): https://doi.org/10.5281/zenodo.25538548
- Concept DOI: https://doi.org/10.5281/zenodo.24763403

## Release build (v1.0.5)

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25549259
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Release build (v1.0.6)

- Released version: 1.0.6, https://doi.org/10.5281/zenodo.25638731
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Release build

- Released version: 1.0.7, https://doi.org/10.5281/zenodo.25642882
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

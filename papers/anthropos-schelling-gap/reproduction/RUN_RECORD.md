# Run record, version 1.0.7

- Revision trigger: post-release review of v1.0.6 (`doi:10.5281/zenodo.25548778`).
- Concept DOI: `10.5281/zenodo.24704421`
- All four Python verification scripts (preserved unchanged from v1.0.6) were run in dual isolated modes (`python3 -I -B` and `python3 -I -B -O`), all exiting 0 with byte-identical output:
  - `verify_schelling_gap_v4.py --all`: `SCHELLING_GAP_PASS`
  - `replay_schelling_checks.py`: `PASS`
  - `verify_vanishing_cost_tiebreak.py`: `VANISHING_COST_TIEBREAK_PASS grid_points=1001 ramp_cases=3 floor_deltas=4 fig6_zero_stay=1 fig6_zero_move=0 ex3_zero_stay=2 ex3_zero_move=1 boundary_ok=True`
  - `verify_lipschitz_and_concave_fig6_20261215.py`: `LIPSCHITZ_CONCAVE_FIG6_VERIFIED pairs=20 grid_checks=400 identity_points=209 witnesses=4 counterexamples=3`
- Lean 4 files (`proof_files/C1..C3/Proof.lean`): preserved byte-identical from v1.0.3 (`lean` compiler not installed in this environment; not re-executed).
- PDF (`paper/main.pdf`): 18 pages (US Letter), compiled via 2-pass `pdflatex` with zero errors and zero warnings (one pre-existing 7.75pt overfull hbox in Appendix verbatim listing line 589). Pages 1 and 2 visually inspected.

## Release build

- Released version: 1.0.7, https://doi.org/10.5281/zenodo.25602389
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

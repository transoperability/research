# Infinitesimal angle bases and a reflection ambiguity in planar Laman frameworks

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `raw/techne_iar_solver.log`
- `verification/check_techne_witnesses.py`
- `verification/check_techne_witnesses_v2.py`
- `verification/check_techne_witnesses_v3.py`
- `verification/mapping_techne.md`
- `verification/mapping_techne_v2.md`
- `verification/mapping_techne_v3.md`
- `verification/mapping_techne_v4.md`
- `verification/scripts/techne_L19.py`
- `verification/scripts/techne_analytic_k4e.py`
- `verification/scripts/techne_angle_rigidity.py`
- `verification/scripts/techne_gar_check.py`
- `verification/scripts/techne_gar_n6.py`
- `verification/scripts/techne_l19_adv.py`
- `verification/scripts/techne_l19_fast_gar.py`
- `verification/scripts/techne_l19_fast_mp.py`
- `verification/scripts/techne_l19_gar.py`
- `verification/scripts/techne_l19_min_gar.py`
- `verification/scripts/techne_l19_standalone.py`
- `verification/scripts/techne_l19_true_gar.py`
- `witnesses/l19_witness.json`
- `witnesses/s36_counterexample.json`

## Dependencies

- Python 3 (standard library only) for `verification/scripts/techne_angle_rigidity.py`.
- Python 3 with `numpy` and `scipy` for `verification/check_techne_witnesses_v3.py`, `verification/scripts/techne_analytic_k4e.py`, `verification/scripts/techne_gar_n6.py`, and the auxiliary numerical scripts under `verification/scripts/`.

## Replay

Run from this folder (`techne-angle-rigidity-1.0.3/`):

- **Primary witness check (with `assert` checks active):**
  `python3 -I -B verification/check_techne_witnesses_v3.py`
- **Optimized stdout comparison (same output, `assert` disabled under `-O`):**
  `python3 -I -B -O verification/check_techne_witnesses_v3.py`
- **Linear rank and analytic construction check:**
  `PYTHONPATH=verification/scripts python3 verification/scripts/techne_angle_rigidity.py`
- **Four-vertex ($K_4-e$) floating-point signed-ray checks:**
  `PYTHONPATH=verification/scripts python3 verification/scripts/techne_analytic_k4e.py` (fixed 4-angle choice, 1,000 placements, seed `123`)
  `PYTHONPATH=verification/scripts python3 verification/scripts/techne_gar_n6.py` (lines 7--52 compute the 4-choice `891/95` split on 986 filtered placements, seed `999`, followed by $n=6$ numerical searches)
- **Auxiliary witness-generation scripts (`verification/scripts/techne_l19_{fast_gar,fast_mp,standalone,true_gar}.py`):**
  Run from this folder with `PYTHONPATH=verification/scripts python3 verification/scripts/<script>.py`. Each script writes `l19_witness_generated.json` into a fresh per-run temporary directory (`tempfile.mkdtemp(prefix="angle_rigidity_replay_")`) and leaves `witnesses/l19_witness.json` untouched.

Project sites:
- https://www.transoperability.com/
- https://www.transoperability.org/

Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT

Scope of the replay
-------------------
The primary v3 checker tests the rational witnesses and the bounded search. The rank census and the two numerical ray counts are separate checks. The four-choice sample uses only the opening K4-e block of techne_gar_n6.py. Its later searches and the other historical exploration scripts are not part of these checks. The ray counts use floating-point arithmetic for the indicated choices only, regardless of legacy function names or exploratory comments. The Lean development is not included.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25226187

# Robust minimum redundancy arrays for 15 to 20 sensors

Read [the paper](paper/main.pdf). The optimal apertures for 15–18 sensors are 42, 47, 53 and 59. The 19- and 20-sensor arrays attain apertures 66 and 72, with conditional upper bounds in the paper.

This archive contains source, witnesses, manifests, the 59 base CNFs, record checks and the scope of the LRAT replay. For 15–18 sensors the LRAT record covers 59 formulas, including two uniqueness formulas. For 19 and 20 sensors the records cover 720 and 12,436 cubes, respectively. Their compressed DRAT files are companion inputs. The N=20 apertures 83–95 use the rational Fourier calculation.

Run the witness and record commands from §4 of the paper at the ZIP root. For the base witness and encoding checks use the commands below.

    cd base
    python3 -B replay.py quick
    python3 -B replay.py encoding

## Replay the proofs

The `companion/` directory records the dataset files, their sizes and MD5 values, and the per-proof SHA-256 inventory for each record.

Download the [15–19 sensor dataset](https://doi.org/10.5281/zenodo.24710432) (59 base formulas and 720 cubes) and the [20-sensor dataset](https://doi.org/10.5281/zenodo.24710467) (12,436 cubes). Keep each dataset in its own directory. Check its `SHA256SUMS.txt` there before extracting its proof archives. In the commands below, `dataset_15_19` and `dataset_20` are the two download directories relative to the root of this archive. Extract all proof ZIPs directly into this root, so the members are found at these paths.

| Scope | Path after extraction |
|---|---|
| N=15–18 | `base/certificates/rmra_N15_L42_uniq.core.drat.xz` and the other base cores |
| N=19 | `n19/proofs/L67_cube_01_000000.core.xz` and the other cubes |
| N=20 | `n20/proofs/L73/c0.core.xz` and the other cubes |

    shasum -a 256 -c SHA256SUMS
    (cd dataset_15_19 && shasum -a 256 -c SHA256SUMS.txt)
    (cd dataset_20 && shasum -a 256 -c SHA256SUMS.txt)
    for archive in dataset_15_19/rmra-15-19-proofs-*.zip dataset_20/rmra-20-proofs-*.zip; do
        unzip -q "$archive" -d . || exit 1
    done

Use Python 3.11 or later with `python-sat==1.9.dev22`, `drat-trim`, and the CakeML checker `cake_lpr` (revision `033aad53`). Put both checkers on PATH or specify their paths with `--drat-trim` and `--cake-lpr`. Temporary uncompressed proofs and hints are deleted after each case. Use `--scratch DIR` to select a disk with enough free space for a case.

    python3 -IB verification/replay_lrat.py --case rmra_N15_L42_uniq --case L67_cube_01_000000 --case N20_L73_0
    python3 -IB verification/replay_lrat.py --all

The program verifies the CNF and compressed proof SHA-256 values before checking the refutation and generating LRAT hints with `drat-trim`. It requires the CakeML checker to accept those hints. Adding `--formulas-only` compares CNF hashes without reading the compressed proofs. Full proof replay can take substantially longer.

The per-case CakeML acceptance records for N=15–18 and N=20 are in `verification/LRAT_VERDICTS.tsv`. For N=19, see `n19/raw/cake19_log.jsonl` and `n19/verification/n19_cake_outputs.tar.xz`. These files record saved checker results. The commands above run the certifying programs on the proof bytes.

    python3 -IB verification/replay_lrat.py --saved-verdicts
    python3 -IB n19/verification/check_n19_lrat.py

The saved-verdict command covers the 59 base formulas and all 12,436
N=20 cubes. The separate N=19 command checks its manifest, JSONL records
and archived checker outputs.

Run the witness and partial boundary proofs from the archive root with Lean 4.35.0.

    lean +leanprover/lean4:v4.35.0 lean/RMRA19Witness.lean
    lean +leanprover/lean4:v4.35.0 lean/RMRA20Witness.lean
    lean +leanprover/lean4:v4.35.0 -DwarningAsError=true lean/RMRABoundary.lean

The boundary proof covers forced near-end sensors, distinct pairs at each interior lag, high-lag convolution, reflection, abstract surplus inequalities and the pair, coverage and deletion clause families. The remaining formal obligations are listed in the paper.

### Exact unit-circle cut and proof records

Run `python3 -I -B verification/check_record_bridge.py .` with the PySAT dependency installed. The check reconstructs the base clauses and units and verifies the link from the cut to the archived refutations. The arithmetic proof is in `lean/RMRAPythagoreanC2.lean`. The companion archives continue to supply the proof bytes.

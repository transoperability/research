# Main-table lower-bound files

For retained proofs use the exact pair in `retained.json`. Each file is indexed by SHA-256, name and size. The light bundle contains the archived logs and the DRAT checker source. The 12 retained large pairs are stored separately; a custodian can supply them case by case.
The retained inventory records the hash of each corresponding historical checker log and the
retained CNF digest under the same case identifier. The historical terminal logs have no embedded
input digest. Seven retained CNF digests also occur in the archived JSONL records. Six occurrences are accepted replays. The seventh is the earlier `(4,4,4,4)` `KISSAT_TIMEOUT` record.
To recheck a binding, use the retained manifest and replay the exact pair.

The two historical JSONL logs record 92 and 16 accepted replays. Six of the 92 overlap with the 12 retained files. The union is 114. A logged hash is provenance for the old feed to the solver; the fresh DRAT below gives an independently replayable lower bound.

To rebuild a formula in a temporary directory and compare its SHA-256 against the manifest or an acceptance record, run `python3 -B verify.py regen --case 4_4_4_5_m6`. The same command accepts case IDs from the main table and Appendix C (four dimensions followed by `_m` and the question budget). It does not replay a refutation.

With Python and a Kissat 4.0-compatible executable on PATH, choose the dimensions and one fewer query than the table value. From the bundle root, for example:

```sh
python3 code/encoder.py dimacs 2 2 2 9 7 fresh.cnf
shasum -a 256 fresh.cnf
kissat --no-binary fresh.cnf fresh.drat
cc -O2 -D_GNU_SOURCE vendor/drat-trim.c -o drat-trim
./drat-trim fresh.cnf fresh.drat
```

For the Python encoder's `solve` and `cell` commands, set `KISSAT` to the executable path if it is outside PATH. Expect the solver's return code 20 and the checker's `s VERIFIED`. Compare the CNF hash to the archived row when it has a recorded digest. A different solver build may emit a different valid proof. The encoder represents separability of every pair by its coordinates of disagreement; coordinate-wise colour renaming and reordering the question list justify the symmetry constraints, as explained in the note. The old run scripts and accepted hashes are retained in the project archive.

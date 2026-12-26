# Reproducibility companion

Salt Competition and Calibration in Cucurbituril Binding Models

Run `shasum -a 256 -c SHA256SUMS` and `python3 -I -B -O verify.py` from this folder. The verifier checks the examples indicated in its output. The paper contains the general proofs. `Identities.lean` checks selected algebraic identities with Lean 4.35.0 and Mathlib. Use `lake env lean /path/to/Identities.lean` in a compatible Mathlib project.

The file lists seven measured affinities and reported margins transcribed from Buczkowski, Journal of Molecular Liquids 345, 117857, DOI 10.1016/j.molliq.2021.117857, Table 2.

`affinity.csv` also carries the table's enthalpy, entropy and free-energy columns; the verifier checks that each row's affinity interval and free-energy interval agree at 298.15 K. `CB8_ranked_statistics.csv` is the SAMPL8 CB[8] ranked-statistics table (samplchallenges/SAMPL8, commit ae85dbd542fea45819112200b4247cddb2e1f331); the verifier recomputes the centered errors.

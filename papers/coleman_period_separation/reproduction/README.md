# Weight-Five Coleman Period Separation at Three Split Primes

Henry Chan Jung · B2AGI · TRANSOPERABILITY

Build: tectonic paper.tex
Verify file hashes: shasum -a 256 -c SHA256SUMS

Run the period-ratio calculation:
python3 -I -B -O verify_coleman_residues.py

Expected final line: COLEMAN_PERIOD_SEPARATION_PASS

Run the independent mixed-period calculation, once for each of 73, 97 and 193:
python3 -I -B -O verify_mixed_period.py 73 --precision 3

Recompute the seven fixed inputs of the mixed-period check (prints MIXED_INPUTS_DERIVED_PASS):
python3 -I -B -O derive_mixed_inputs.py

Replay the arithmetic proof in a Lean 4.35.0 project with Mathlib:
lake env lean /path/to/ResidualChecks.lean

The two numerical implementations use exact integer arithmetic.
The Lean file checks congruences and nonvanishing from the stated inputs.
The package certifies the numerical separation and does not establish
the full depth-five point count.


Version 1.1.2: adds derive_mixed_inputs.py, which recomputes every fixed input of the mixed-period check, and one sentence in the paper describing them. Results unchanged.

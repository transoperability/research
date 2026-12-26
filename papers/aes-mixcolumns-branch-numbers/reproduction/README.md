# AES MixColumns branch numbers and finite XOR exclusion margins

Henry Chan Jung · B2AGI · TRANSOPERABILITY

## Replay

Use Python 3.9 or newer and Lean 4.35.0. Run from the extracted folder.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verification/verify.py
    python3 -I -B -O evidence_minors_and_gf4_circuit.py
    lean -DwarningAsError=true verification/MixColD6Lemma1Transfer.lean
    lean -DwarningAsError=true verification/MixColDeltaPort.lean

The main Python verifier prints ALL PASS. The second Python command checks 69 nonzero minors and the 14-gate small-field circuit. The reference modules under raw/ supply computations and are not standalone pass/fail checks.

The finite calculation at dimension 32 stops at 65. Establishing a 65-gate circuit lower bound still requires a transfer theorem. The Lean recurrence uses native_decide and the circuit exclusion theorem takes the transfer implication as a hypothesis.

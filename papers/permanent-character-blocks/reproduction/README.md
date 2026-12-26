# Character blocks of a permanent

From the extracted archive root:

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verification/check_gaussian_example.py
    cc -std=c99 -O3 -Wall -Wextra -Werror verification/check_gaussian_example.c -o gaussian-check
    ./gaussian-check
    lean -DwarningAsError=true verification/PermanentBlocks.lean

The scripts check the exact rank-two witness and finite identities.
The Python checker also compares the defining sum and the normalized
trace for both nonreal characters of C3 in exact cyclotomic arithmetic.
It tests both the self and mixed forms and rejects the unconjugated projector.
The expected permanent is 399667104 and the positive difference
in the Rayleigh inequality is 144169952.

The included lean-toolchain selects Lean 4.35.0 when run with Elan.

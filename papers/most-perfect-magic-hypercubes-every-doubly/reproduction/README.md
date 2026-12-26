# Most-Perfect Magic Hypercubes of Every Doubly Even Order and Every Dimension, and the Mixed-Box Threshold

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.3 (2026-12-25)

## Contents

- `paper/main.tex`, `paper/main.pdf`: Full manuscript (byte-identical to the standalone PDF distributed alongside this archive).
- `data/witness_4_18_30.csv`: Explicit 2,160-entry minimal mixed most-perfect magic hyperbox of shape (4, 18, 30) (SHA-256: `0b70e62abdc6471f46e92cb8bf0e15910b0b1b32e0a9ed171c19c88862a896bc`).
- `code/verify_witness_4_18_30_direct.py`: Standalone direct checker that reads `data/witness_4_18_30.csv` without using any construction formula and verifies Bhargava's definition (bijection, 6,480 cyclic 2x2 faces, 2,160 cyclic 2x2x2 sub-cubes, 1,080 distinct antipodal pairs (checked from 2,160 starting cells), 732 orthogonal lines, and 48 directed great-pandiagonal orbits (24 distinct cell sets) of length 180). Supports `--negative` (swaps `(0,0,0)` and `(0,1,0)`, exits `1`) and exits `2` on unknown flags.
- `code/independent_check_bk.py`: Independent brute-force backtracking and recursive direct-sum factorization checker (order-4 2D count = 384, Bhargava Corollary 11(b), OEIS A051235, order-8 3D cube count; `6x6 brute most-perfect = skipped` by default unless `--six` is passed). Emits `INDEPENDENT_CHECK_BK_PASS`, supports `--negative` (exits `1`), and exits `2` on unknown flags.
- `code/verify_bhargava_2609_most_perfect.py` and `.c`: Pure-integer Python and ISO C99 verifiers for Theorems 1–4.
- `code/verify_bhargava_mixed_hyperboxes.py` and `.c`: Pure-integer Python and ISO C99 verifiers for the mixed-box threshold, finite search of 4,692 chains below N = 2,160, (4, 18, 30) enumeration, and infinite family (16, 2a, 2b).
- `code/verify_hyperbox_4_18_30_witness.py` and `.c`: Pure-integer Python and ISO C99 verifiers for the canonical (4, 18, 30) witness box.
- `lean/`: Three Pure-`Init` Lean 4.35.0 formalization files (`Bhargava2609MostPerfectHypercubes.lean`, `BhargavaMixedHyperboxes.lean`, `Hyperbox4x18x30Witness.lean`). These formalize auxiliary arithmetic and algebraic identities (e.g., `thm5_kr_6_10_14_universal_impossibility`: `p^2 - 1 < 2qp`, `thm9_minimal_4_18_30_exact_enumeration`: `128 * 9! * 15!`, `thm10_infinite_family_interval_inclusion`: interval inequality for `a >= 9`), not full machine-checked proofs of the main enumeration or search theorems. Note: the `lean` binary was not installed in the final packaging environment.
- `CHANGELOG.md`: Release history through v1.0.2.
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 digests for all files in this archive (excluding `SHA256SUMS` itself).

## Reproduction Commands

```bash
python3 -I -B code/verify_witness_4_18_30_direct.py
python3 -I -B code/verify_witness_4_18_30_direct.py --negative   # expected exit 1
python3 -I -B code/independent_check_bk.py
python3 -I -B code/independent_check_bk.py --negative            # expected exit 1
python3 -I -B code/verify_bhargava_2609_most_perfect.py
python3 -I -B code/verify_bhargava_mixed_hyperboxes.py
python3 -I -B code/verify_hyperbox_4_18_30_witness.py

gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic code/verify_bhargava_2609_most_perfect.c -o /tmp/v1 && /tmp/v1
gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_bhargava_mixed_hyperboxes.c -o /tmp/v2 && /tmp/v2
gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_hyperbox_4_18_30_witness.c -o /tmp/v3 && /tmp/v3
```

Note: `-O2` is recommended for `verify_bhargava_2609_most_perfect.c` with GCC to avoid a recursive-inlining `-Werror=array-bounds` false positive at `-O3`.

Prior release archive (v1.0.2): https://doi.org/10.5281/zenodo.25617897

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626587

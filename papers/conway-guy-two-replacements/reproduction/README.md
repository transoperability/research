# Two Changes to Conway–Guy Sets Below Shen’s Bound

This package contains the manuscript PDF, its LaTeX source and three exact integer checks. The paper answers the universal statement in Le Shen’s [§5(1)](https://arxiv.org/html/2612.17291v1#S5) negatively. It exhibits a set in every dimension 13–48 and proves when each of the specified offsets first falls below the height bound and when a collision persists. It also gives the exact minimum over all retained cores in dimension 13.

## Reproduce

Extract the archive into an empty directory. Run the following from that directory with Python 3.9 or later. The verification scripts use only the standard library.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B verification/check_finite_ranges.py
    python3 -I -B verification/check_witnesses.py
    python3 -B verification/check_dimension13.py

The first program checks the five finite intervals in Theorem 1. Its ten checks end with 'TOTAL_GATES: 10 OF 10'. Its two mathematical rejection cases test an offset perturbation and pre-entry height. The second program directly enumerates all 8,192 subset sums of the example at dimension 13, tests the entry identities for 25 offsets, and verifies 7,949 explicit collision witnesses through dimension 500. The last program checks all 78 retained cores in dimension 13 and reports the only two non-seed heights below 2810, namely 2567 and 2569. Sections 2 and 3 prove entry and persistence for all offsets.

Build the PDF with 'tectonic -X compile -C --untrusted main.tex' using the standard LaTeX bundle. The archive retains the PDF corresponding to this source. Verification used Python 3.14.3.

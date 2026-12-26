# Compact replay of the remaining 53 cells

The proof of the lower bound is unchanged in its statement. The profile
replay supplies a single finite join for these 53 cells. Exact arithmetic
reconstructs 17,441 profiles. The enumerator loops over contact counts
before calculating losses and agrees profile for profile with the earlier
enumerator, which starts with losses. It uses the corrected μ₉ bound.

For a half with c words and u holes, let its parity classes have sizes a
and b, and split the holes by the classes of centres that could have
covered them within the half. If the counts are h_a and h_b, the full-cube
parity classes contain at least a+h_a and b+h_b words. Each class has at
most 56 words by the parity exclusion and the 107-word budget. The two
loss equations then determine the losses from the hole and contact counts.
In the parity extension of the half, some coordinate contributes at
least (10c+u−512)/10 to total excess. The degree bound for that coordinate
and the contact-loss inequalities in the supplementary proof exclude
rows directly. Either parity layer of a surviving row can be transported
to the even layer by a translation.

## Whole-cube transfer

A verified exclusion for a whole-cube model at a fixed size a and
loss upper bound L' also excludes a smaller loss L on the same
representative. The sole changing row requires a larger covered union as
L decreases, and its admissibility test can only fix more centres to
zero. In the precheck, single-root candidates and the exchange-energy
condition are independent of the nonnegative slack. Lower loss increases
the required clique size. Intersecting with a subset preserves the pair
conditions and the energy condition on every subset. Negative slack is
excluded by the packing bound. This argument also transfers a closed
branch proof from its source root. The archived branch checkers build
their root from (a,L',P) and the whole-cube rows. The source root has no
row constraining c or u. The scoped half-cube records below keep their
original c and u restrictions and retain the equality rows they were
verified against.

The sources used by the profile checker are (24,18), (25,26), (26,27),
and (27,30). The destination table checks the catalogue requirements
for all target losses actually permitted by the checker, including
targets below the six originally reviewed keys. It contains 150 layers, with the target clique size given by
\(t_{\rm target}=3a-L_{\rm target}-3k\).
The extra source check binds 26 shards to 52 verified frozen signatures.
The two earlier sources use their existing signature binding and exact
replay for shard 0207. The (27,30) branch roster remains part of the
proof. Exact archived kernel receipts are used at their logged loss and
profile scope. The file checksum identifies each receipt and its
catalogue and stream. None of these kernel receipts is transferred
across its F2 equation.

Of the 50 cells settled by the common check, 44 have profiles that
are excluded by its rules and six have no admissible profile by the
loss lower bound: (52,26), (52,27), (53,18), (53,19), (53,20), and (53,21). The remaining 13 profiles occur in (52,41), (52,42) and (52,43).
They are precisely the previously checked cases at keys (28,26) and
(28,27); there are respectively 2, 5 and 6 such profiles in those cells.
The scoped nominal proofs and their checked fallback rays are linked in
the replay table. Existing source verification is reused. See
`SCOPED_RAYS.log` for the fresh exact replay of the stored rays.

## Replaying the join

From the root of the small replay kit, run:

```sh
shasum -a 256 -c SHA256SUMS
python3 -B archive/final_warp_20261128/check_profile_cover.py reproduced
cmp archive/final_warp_20261128/result_release/PROFILES.tsv reproduced/PROFILES.tsv
cmp archive/final_warp_20261128/result_release/COVERAGE.json reproduced/COVERAGE.json
```

This is a profile-to-verified-receipt check. The detached catalogue and
certificate ZIPs are required to replay the mathematical certificates
behind those receipts. The source metadata, complete archive restoration,
independent review of the new scope, and final assembly remain part of
the release review.

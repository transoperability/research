# Case 2a and its Lean checks

The election model and the construction that preserves representation are proved in the paper. The Lean module checks these implications after their hypotheses are derived from that model.

| Declaration | Checked implication |
| --- | --- |
| `case2a_reqY_le_one_of_k_le_n` | For k ≤ n, starting from a zero quota, one additional singleton ballot requires at most one seat. |
| `case2a_small_k_impossible` | The one-seat loss bounds and quota counts force more than n voters. |
| `case2a_large_k_seat_budget` | For k ≥ n, original quotas, reserved coverage and the new quota fit within k under the stated counts. |
| `case2a_strict_transfer_impossible` | A feasible strict improvement contradicts optimality and the unchanged comparison score. |

Run `lean -DwarningAsError=true verification/PartyApprovalCase2a.lean`. The manuscript contains the full theorem and its proof.

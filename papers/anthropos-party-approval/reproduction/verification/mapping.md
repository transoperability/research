STATUS: COMPLETE

# Formal Verification Mapping — `PartyApprovalWPR.lean`

Zero Mathlib dependencies (`Init` only). Zero `sorry` / `sorryAx`. Checked with `$HOME/.elan/bin/lean -DwarningAsError=true`.

## Claim-to-Theorem Mapping

| Claim | Theorem(s) in `PartyApprovalWPR.lean` | What is proved |
| --- | --- | --- |
| `C1` | `sCC_replace_uncov`, `sCC_replace_cov`, `wpr_ccav_case1_universal`, `wpr_ccav_case1_concrete` | Universal `Case 1` SP-UV soundness of `WPR-CCAV` for arbitrary `(k, m, n)` and any strict order `gt` (`h_irrefl`, `h_asym`) whenever `W* ∈ WPR(A', k)`. |
| `C1` | `case2b_pigeonhole_impossible` | Universal `Case 2b` (`ell = 1`, `y ∉ A_i`) integer pigeonhole impossibility for arbitrary `n ≥ 1, k ≥ 1, f ≥ 1`: disjoint quota and free-party loss counts violate `≤ n - 1`. |
| `C2` | `wpr_ccav_refutation_3_4_18_A`, `wpr_ccav_refutation_3_4_18_Ap` | Exact `(k=3, m=4, n=18)` `Case 2c` strict-score SP-UV refutation of `WPR-CCAV` (`W* = [1,1,0,1]` unrepresented on `{a}`, `sCC = 17` max; `W' = [2,0,1,0]` unique strict `sCC`-maximizer in `WPR(A', 3)` with `16 > 15`). |
| `C2` | `wpr_ccav_refutation_3_4_24_A`, `wpr_ccav_refutation_3_4_24_Ap` | Exact `(k=3, m=4, n=24)` `Case 2c` refutation of `WPR-CCAV` under both party-lex and `appSum` (`W* = [0,1,1,1]` unique max `23 > 22`; `W' = [1,2,0,0]` achieves max `(sCC=20, appSum=36)`). |
| `C2` | `pure_ccav_appsum_refutation_2_4_7` | Exact `(k=2, m=4, n=7)` (`req = 0` everywhere) SP-UV refutation of unconstrained `CCAV + appSum`. |
| `C2` | `hard_pareto_wpr_ccav_refutation_2_4_4` | Exact `(k=2, m=4, n=4)` SP-UV refutation of `WPR-CCAV` with hard Pareto optimality filter (`[1,4,9,10] -> [1,4,9,2]`). |
| Negative control | falsified `sCC` rejection theorem in `PartyApprovalWPR.lean` | Rejects falsified `sCC` claim on `prof18Ap`. |

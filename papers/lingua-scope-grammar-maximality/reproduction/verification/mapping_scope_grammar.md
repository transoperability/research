# Claim to replay mapping

- The component product and the conditional inequality use countR_eq_sum_comp_prod and component_bound_implies_maximality in ScopeGrammarBounds.lean. The numerical convolution is evaluated through eight atoms in Lean and through 200 in Python. The paper proves it by formal power series.
- The Python checker compares the positive recurrences against the truth-table oracle and replays both one-negation counts. The product-sum factorization is justified for every length in the paper. The cubic recurrence has a finite comparison on 382 skeletons.
- The two formulas producing one Boolean class are proved equal in demorgan_scope_collision. The three-atom example has six distinct truth tables among seven grammatical parses.
- raw/build_scope_certs.py recompiles the C sources and compares all rows to scope_n23_certs.json.gz. The tested ranges are two to 23 atoms for the root, reading and increment counts, and three to 17 for the suffix splits.

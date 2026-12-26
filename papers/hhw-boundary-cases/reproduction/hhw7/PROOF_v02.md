# Two-reply transport in HHW7, the AUTO certificate, and the cost at the next order

2026-11-14 · v02. Keeps the mathematical content of v01; wording and spacing corrected.

## 1. Model and prior sources

n items containing exactly d defectives are identified by noiseless adaptive OR tests. Any subset may be queried, and there is no separate answer-submission test at the final identification. We reread Leu2008's definitions on printed pp. 563–566, Lemmas 2.1, 2.2, 2.8, 2.10 and Theorem 3.4. The source text is a local text copy of the original, and the hash of the source text from the previous cycle is in the existing SOURCE_MANIFEST. [Leu source](https://doi.org/10.1017/S1446181108000175)

The method uses candidate inclusion, the information-theoretic lower bound, decision-tree replay and the product model. The archive supplies the AUTO certificate format, a checker for the U/V states and the explicit transport check. Priority against the finite tables remains open.

The first-test reduction uses M(6,18)=17, partial strategies and Leu's theorems. U=F(20,6;[7,56]), V=F(20,6;[7,25]), and M(7,21)=4+min(C(U),C(V)). F is the set of weight-6 secrets that intersect each positive mask.

## 2. Two-reply transport for S4

Let A0, A1 be the negative and positive children after asking q=200 in U, and B0, B1 those after asking q=224 in V. p=[5,6,7,0,1,2,3,4,8,…,19] gives p(A1)=B1. Both have size 11,719.

r=(3 5) gives r(A0)⊂B0. In A0, 3, 6, 7 are good and {0,1,2}, {4,5} are each positive. After the swap, 5, 6, 7 are good and {0,1,2}, {3,4} are positive. Hence {0,3,4} is also positive. The sizes are 5,292 vs 7,294, a difference of 2,002. Secret 1799 refutes the reverse inclusion.

For any permutation π, OR(π(s),q)=OR(s,π⁻¹(q)). Inverse-permuting the queries of the virtual policy gives the same answers, so the next adaptive query is also determined from the same history. The final identified value is also inverse-permuted. Restricting the candidates to a subfamily does not increase the cost, since the original policy identifies each secret.

Therefore, if a V15 strategy starts with 224, U attaches a 14-test policy corresponding to each of the two answers after 200 and finishes in 15 tests. From the existing V15 root restriction and C(U),C(V)∈{15,16}, it follows that C(U)≤C(V) and M(7,21)=4+C(U). We do not extend this condition to a cost ordering of general records.

Separate code checked, on all of both children of the actual U, the coordinate-wise replies for the 20 coordinates, the final inverse permutation, and 8 further adaptive queries each. 476,308 checks in total. Preservation for every subset query follows from the OR of the coordinate-wise equalities. The inclusion chains 192⊂448⊂960 and 72⊂200⊂456 were also matched against the actual sets.

## 3. Induction that accepts the prototype lower-bound certificate

Each node records a budget k and a state (d,a,H). a is the set of active items still undetermined, d the number of defectives among them, and H the subsets each of which is positive. The candidates are the weight-d masks in a that hit every h∈H. The exact number of candidates is counted by inclusion–exclusion.

If a positive singleton arises, that item is a known defective. Remove it from a, decrease d by 1, and delete the positive conditions containing that item, since they are already satisfied. In the other conditions, delete inactive coordinates. Removing duplicate and superset positive conditions, and permuting coordinates, preserve candidates, OR replies and cost. Contradictory states are not linked as hard children.

Permutations of items with the same membership signature with respect to H fix the state. Choosing only how many items to select in each signature cell and taking the ascending prefix as the representative covers all queries under that subgroup. There is no need to compute the full automorphism group. The empty query and the query of all active items have constant replies. A query containing an already-known defective also has a constant reply, and good items can be deleted from queries.

If there are two or more candidates, the initial constant-reply queries of a successful policy can be removed. The first informative query that remains is necessarily isomorphic to one of the representatives above. For each such representative, one reply must have more than 2^(k−1) candidates, or an earlier node must be a (k−1)-test impossible node for exactly the same child state. Induction on node number and budget excludes every first informative query. This is the quantifier order of the lower bound: ∀ query ∃ hard answer.

In the prototype, -3 denotes a constant reply and -1 denotes child information count. A direct DAG link must point to an earlier node, and the budget must decrease by exactly 1. We also checked that the roots in the files equal the actual U/V. The new consumer uses no numeric M/G lower-bound table.

## 4. How queries omitted in AUTO are verified

After the original certificates passed, the -3/-1 links were deleted from the files. Each AUTO node records only its hard direct DAG links. The consumer still generates query representatives for every signature cell and counts the exact positive and negative candidate numbers for each query.

If there is no explicit link, the query must have a constant reply, or one child's candidate count must exceed 2^(k−1). If neither holds, it is rejected as "missing hard child". Explicit links must pass the same state, budget and DAG checks as in the prototype. Hence omission does not remove any proof obligation. It moves repeated data in the file into deterministic recomputation by the consumer.

Both the prototype and AUTO were matched on 40 small models (39 distinct contracts) against the minimax over all OR queries without symmetry reduction. 7 tampered prototype copies and 5 tampered AUTO copies were rejected. Assumptions, quantification, original objects, special cases and circularity were checked following verifier_patterns 5/10/18/19/35/40/58. No step presupposes U15 impossibility.

## 5. Actual verdict and return to the original problem

All prototype records, U 153,495 / V 116,093, were read and PASS was obtained. Query-representative links number 103,064,285 / 71,176,837 respectively. Nodes actually reachable from the root number 151,803 / 114,751, and the rest were also checked. AUTO also passed with the same query counts and roots.

The 16-test upper bounds replay on all 17,011 secrets of U and 19,013 secrets of V. Hence C(U)=C(V)=16. The reduction gives C(S)=17, M(6,20)=18 and M(7,21)=20. The reduction uses the base certificates listed for its numerical premises.

## 6. What increases the cost when moving to the next order

L(F), obtained by attaching one known defective and two known good items to each secret of F, has C(L(F))=C(F). For the upper bound, use the existing policy. For the reverse direction, compute the answers to queries containing the fixed defective without testing, delete the fixed items from the remaining queries, and simulate with F's policy. On 10 small contracts, the minimax over all OR queries also confirmed equality.

The product with T, in which exactly one of a separate three items is defective, satisfies C(F×T)≤C(F)+2. After solving F, ask the new item 20, and if negative ask 21; this identifies up to 22. Attaching this to the actual 16-test strategies of U/V, all U 51,033 / V 57,039 configurations were replayed; the worst case was 18 tests.

These subfamilies lie in U'=F([7,56]) and V'=F([7,25]) on (23,7), whose full sizes are 109,565 and 121,941. The triple product gives no budget-18 impossibility certificate for the full families. Fixed additions leave the cost unchanged.

Nor is the cost of an independent product always the sum of the individual costs. The exact value of 1-of-5×1-of-3, which Leu 2.10 attributes to Chang–Hwang, is ⌈log₂15⌉=4, less than the separate costs 3+2. A small minimax reconfirmed 4. This is a control against a known result.

The next question is to find a core in which the location of the new defective and the configuration of the old defectives are coupled, so that it cannot be split into two separate questions. To connect this to a proof of HHW8, one must also produce evidence that this core actually enters a branch and exceeds the required budget.

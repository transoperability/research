# Proof returning the two-core lower bounds to the original 24-item problem

The exact number of defectives is known, noiseless OR tests on all subsets are allowed, and the next test is chosen adaptively from the full history. The cost is the maximum number of tests over all secrets. C(F) is this cost for a family F.

The paper and its bundled replays establish M(6,18)=17, M(7,21)=20 and the lower bound 16 for U7/V7. Lemma 2 proves the product rule. The four large certificates use the external leaf mappings for M/U7/V7/S7. Consumer v04 and mapping v03 bind M_H1(d6)/M_FIX1_H1 and the two triples with intersection 2 to their actual states. LEAF_EXTENSION_TEST_v01.json records 923,440 images of 35 leaves and the k=17 rejections. This check certifies the mappings. The base numerical bounds are inputs to it.

## 1. The statement to be closed

S8=F(23,7;[7]), U8=F(23,7;[7,56]), V8=F(23,7;[7,25]). The goal of this assembly is C(U8)≥19, C(V8)≥19. This is adopted once the four original certificates and the last two certificates pass and the cover below closes. Whether the runs completed is judged from CONSUMPTION_v03.json.

The 89 representatives of informative first tests of U8 go to children impossible in the remaining 17 tests, as follows. Independent binary pair+S7: 42 types; its negative application: 2 types; U200+: 27 types; 9+: 2 types; 72− and its inclusion image 192−: 1 type each; 448+: 14 types. The 134 representatives of V8 are: fixed-defective M(6,20) 45 types and negative application 5 types, independent pair+S7 42 types, 224+ (equivalent to U200+) 39 types, 104+ 2 types, 42+ 1 type. ASSEMBLY_v02.json directly checks original coordinates, polarity, candidate counts, multiplicities and each inclusion. OR preservation for every query is the identity obtained by applying the same coordinate permutation to secrets and queries.

## 2. Intermediate parent links

72− has 21 effective coordinates. SUBPARENT_v01.json partitions the multiplicities of all 2^21 of its queries by signature and covers the 1,354,178 informative queries. Depending on how many items are chosen from the actual positive blocks 3/2, one of S7, two independent pairs, 385+, 129−, 384−, L72 lies inside the corresponding reply. Their lower bound 17 exceeds the remaining 16 tests. Hence C(72−)≥18. For 192−, the 45,508 secrets of 72− are carried over by the inclusion map. The target has 59,067, strictly larger. We do not call the two families a bijection.

In the family of three disjoint triples of 448+, with 67,509 secrets, tests whose child size exceeds 2^16 are excluded by capacity. The remaining 578,465 queries / 138 representatives are 1-of-2×U7 75 types, L9 27 types, L72 8 types (including one permutation), 1537+ 21 types, 3584+ 7 types. The last two certificates give impossibility in the remaining 16 tests.

For the triangle family of V42+, with 88,621 secrets, the existing 10,228-record certificate excludes 203 of the 204 informative representatives. The positive child of the remaining query 448, with 53,572 secrets, is in bijection with 336+ after U200+. The latter is the 16-test impossibility certificate already consumed in the 13:20 cycle. The triangle certificate was replayed from this copy, and all 53,572 images of the bijection were checked again. For the two 17-test-impossible roots V104+ and V480+, the 11,865-record / 45,562-edge certificate, which has no external numeric premises, is replayed from the copy.

## 3. From S8 to the original problem

From Leu (2008) Lemmas 2.2–2.8 and the project base values we obtain M(6,20)=M(6,21)=18, 18≤M(6,22)≤19. The optimum of S8 is 19 or 20. If the first test of a 19-test strategy picks a items inside the triple and b outside, there are 47 informative types. The 15 types with a=2 exceed the remaining 18 tests by the positive-pair lower bound, the 2 types with a=1, b≤1 by the positive-pair lower bound after a negative reply, and the 2 types with a=0, b≤2 by the positive-triple lower bound after a negative reply. The other 28 types contain U8 or V8 in the positive branch. Hence if both cores are 18-test impossible, S8=20.

In the original problem with 23 items and 7 defectives, if the first test has size 1/2, then after a negative reply M(7,22)=M(7,21)=20. If it is an informative test of size 3 or more, the positive branch contains a copy of S8. Hence if S8=20, every first test requires 21 or more in total. Conversely, testing the triple first gives negative M(7,20)=19 and positive S8=20, so M(7,23)=21. Putting d=7 and M(7,21)=20 into Leu Theorem 3.4 gives M(8,24)=23. 23 individual tests is the upper bound.

For each first question, at least one reply must fail. The proof specifies the mapping from each reply child to its lower-bound instance. Some leaves labelled source=[6,20,18] use the lower bound 16 for U7/V7 via that mapping.

## 4. Prior results and difference

The proof uses Leu's subfamily, positive-pair and defective-count reductions. The finite certificates are linked through query covers, reply polarity, budgets and maps in the original coordinates. See [Leu 2008](https://doi.org/10.1017/S1446181108000175), Theorems 2.7/2.8, 3.4 and 3.6/3.7. Priority for the finite values remains open.

This argument concerns the stated boundary case of the HHW conjecture.


## 5. Applying the lower bound directly to every first test of the original 24 items

The following gives a direct first-test argument for the 24-item problem. Du–Hwang’s individual-testing range gives M(8,21)=20 because floor(21×8/8)=21. Alternatively, Leu Lemmas 2.5 and 2.6 give it from M(7,21)=20 and individual testing. Since the smaller-defective-count bound is M(7,21)=20, the hypotheses of Leu’s Proposition 3.3 at (d,n)=(8,21) give M(8,22)=21. M(7,22)=20 follows from good-coordinate padding monotonicity and the upper bound of Leu 2.4 for n>3d. With M(7,22)=20, Proposition 3.3 at (d,n)=(8,22) gives M(8,23)=22. This route does not use M(8,24).

Now take over M(7,23)=21, obtained from S8=20. If the first test on 24 items has size m=1, then after a negative reply M(8,23)=22 tests remain, 23 in total. If m=2,…,16, then after a positive reply Leu 2.7 requires 1+M(7,23)=22 tests, again 23 in total. m=0 or 17,…,24 give constant replies and can be deleted. Hence every first test is excluded, matching the upper bound of 23 individual tests.

ROOT24_v01.json directly counts the 18,386,775 OR answers of the 735,471 original secrets and the 25 size representatives. The sum of multiplicities of the actual queries covered by the representatives is 2^24, and there are 16 informative types. Since the permutation symmetry of all coordinates preserves the original unconstrained family, these 16 types cover every informative first query. This is not a claim to have directly traversed 2^24 × all secrets. This is a supplementary first-query argument for the same conclusion as the main proof’s use of Leu Theorem 3.4.

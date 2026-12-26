# The 18-test threshold between the two HHW8 cores and the original problem

This note gives a hand proof of the reduction and an executable finite upper-bound certificate.

## 1. Statement and base values taken over

The exact number of defectives is known, and error-free OR tests of arbitrary subsets can be performed adaptively. Only the number of tests is counted. C is the optimal worst-case cost of a given candidate family. G(d,n) is the problem with exactly d defectives among n items and the designated triple {0,1,2} positive. Define:

- S8 = G(7,23).
- U8 = F(23,7;[7,56]): two disjoint triples are positive.
- V8 = F(23,7;[7,25]): two triples sharing one item are positive.

The reduction takes M(6,18)=17 and M(7,21)=20 as inputs and uses Leu (2008), Lemmas 2.2–2.8, Propositions 3.3 and 3.8, and Theorem 3.4. The checker below verifies the G(6,19) upper bound on all legal secrets.

The conclusion is the following necessary and sufficient condition.

> **M(8,24)=22 ⇔ C(S8)=19 ⇔ C(U8)≤18 or C(V8)≤18.**
>
> Hence **M(8,24)=23 ⇔ C(U8)≥19 and C(V8)≥19.**

This note proves both directions of the reduction to the 18-test questions for U8 and V8. Those questions are premises of this note.

## 2. First, deriving the needed existing values from the source

From M(6,18)=17, monotonicity in n, and Leu 2.4, M(6,19)=17. Substituting d=6 into Leu 3.4 and using M(7,21)=20 gives M(6,20)=18. Substituting (6,21), (6,22) into Proposition 3.8 gives the upper bounds 18, 19 respectively. Together with monotonicity,

    M(6,21)=18,   18≤M(6,22)≤19.

M(7,20)=19 is obtained from M(7,21)=20 and Leu 2.3. M(7,22)=20 is obtained from monotonicity and Leu 2.4. Leu 2.3 is also used explicitly below.

## 3. The missing negative sibling G(7,20)=18

The lower bound is 1+M(6,19)=18 by Leu 2.7. For the upper bound, the existing UPLIFT policy is written out mathematically as is and checked with a new consumer.

Test items 3, 4 outside the triple A together.

1. If negative, remove those two items. Testing the remaining 18 items, with exactly 7 defectives, individually takes at most 17 more tests, at most 18 in total.
2. If positive, test item 3 once more. If positive, 3 is defective; if negative, 4 is defective. Removing only the one confirmed defective leads into the problem with 19 items, 6 defectives and A positive. Even when item 3 is confirmed good, that good item may be included among the remaining 19. The policy for G(6,19) is also valid on this subfamily. With the remaining 16 tests, the total is 18.

The checker for G619_upper_v01.json recomputes the OR answers and checks the final secret for all 19,124 secrets. It reaches all 38,247 nodes and both children of every query. The base policy uses at most 16 tests. The composed policy identifies all 58,072 secrets in at most 18 tests. Of these, 14,680 take 18 tests and 13,559 paths use known-good padding. The checker rejects all four tampered copies.

This is not the discovery of a new G(7,20) policy but an **independent-implementation recheck and transmission repair** of the existing 2112 UPLIFT. The universal lower bound is taken from the Leu propositions above and the existing M values.

## 4. Possible values of S8 and the 47-type cover

By Leu 2.7 and M(6,22)≥18, C(S8)≥19. Conversely, test one item of the designated triple. If positive, the remainder is M(6,22)≤19; if negative, the remaining 22 items contain a designated positive pair, so by Leu 2.8 the cost is 1+M(6,21)=19. Including the first test, C(S8)≤20. Hence C(S8)∈{19,20}.

If a 19-test strategy exists, only 18 tests remain after the first answer. Suppose the first query picks a items inside A and b outside. Since permutations inside/outside A preserve the **root**, only these numbers need to be considered. Queries with a fixed answer can be deleted from an optimal strategy. The informative queries are a=0,1,2 with 1≤a+b≤16, 47 types in total.

| Type | Number of representatives | Cost lower bound or inclusion after the first answer |
|---|---:|---|
| a=2 | 15 | The positive child contains the designated-pair-positive family. By Leu 2.8, 1+M(6,22)≥19. |
| a=1, b=0 or 1 | 2 | After negative, designated pair positive; cost 1+M(6,21−b)≥19. |
| a=0, b=1 or 2 | 2 | After negative, designated triple positive; by Leu 2.7, 1+M(6,22−b)≥19. |
| a=0, b=3…16 | 14 | The positive child contains all of U8. |
| a=1, b=2…15 | 14 | The positive child contains all of V8. |

The 19 types already exceed the remaining budget of 18 tests. A strategy using one of the remaining 28 types can restrict its positive policy to the contained U8 or V8, so **one of the cores is solved in 18 tests.** This restriction preserves the quantifier order ∃ first query · ∀ reply · ∃ follow-up policy.

Conversely, if U8 is solved in 18 tests, ask {3,4,5} in S8. The positive branch is U8; the negative branch is G(7,20)=18 from §3. If V8 is solved in 18 tests, ask {0,3,4}. The negative branch is 20 items, 7 defectives, designated pair positive, so by Leu 2.8 it costs 1+M(6,19)=18. Both total 19 tests. Hence

    C(S8)=19 iff C(U8)≤18 or C(V8)≤18.

Independent code counted the actual OR partitions for all 84 types at the root (a=0…3, b=0…20). The sum of multiplicities is 2^23, and the sum over the 47 informative types is 7,254,992. The 167,637/109,565/121,941 secrets of S/U/V were enumerated directly, and the 28-type core inclusions and the set equality after coordinate deletion for the two negative siblings were checked. All 47 rows and six fields of an independently prepared cover table were compared and agreed. Root symmetry is not applied as is to sub-positions.

## 5. Returning from S8 to the original HHW8

First, M(7,23)=1+C(S8). If the first query has size 1 or 2, then after a negative reply M(7,22)=20 or M(7,21)=20 respectively, so 21 or more in total. If the size is 3 or more and both answers are possible, the positive child contains the designated-triple-positive family, so at least 1+C(S8) in total. Queries with a fixed answer are deleted. Since C(S8)≤20, the lower bound in all these cases is 1+C(S8). The upper bound that asks the triple first, with S8 on the positive side and M(7,20)=19≤C(S8) on the negative side, attains the same value.

Next, **M(8,23)=22** is checked separately from the unconditional intermediate chain in the proof of Leu 3.4. M(8,21)=20 is obtained from M(7,21)=20 and Leu 2.5/2.6. Putting (d,n)=(8,21) into Proposition 3.3 gives M(8,22)=21. Using M(7,22)=20 and putting (8,22) into the same proposition gives M(8,23)=22. Hence 22≤M(8,24)≤23.

If S8=20, then M(7,23)=21, and substituting d=7 and the premise M(7,21)=20 into Leu 3.4 gives M(8,24)=23.

If S8=19, then M(7,23)=20. With 24 items and 8 defectives, test the first two items. If negative, solve the remaining 22 items in at most 21 more tests. If positive, test one of the two once more to confirm one defective, remove only that one, and solve the 23-item, 7-defective problem in 20 more tests. The worst case is max(1+21,2+20)=22. This matches the lower bound 22 already secured.

Thus the two necessary and sufficient conditions of §1 hold. **The return that 23 tests are required in the original problem if both cores are 18-test impossible** did not exist from the 2112 UPLIFT alone; it arose from this combination with the 47-type cover.

## 6. Prior work and scope

Leu (2008) supplies positive-pair equality, subfamily monotonicity and the reduction to the next defective count. The cover splits 47 types into 19 exclusions and 28 core types. The negative reply for size 2112 has an 18-test policy. Together these establish the equivalence between the 22/23-test threshold in the original problem and the 18-test threshold for the two cores. Priority against the finite tables in Juan and Du–Hwang remains open.

Leu (2008), [publisher source](https://doi.org/10.1017/S1446181108000175), p. 563 for 2.2–2.8, pp. 565–566 for 3.3/3.4 and pp. 567–568 for 3.8.

The reduction requires padding within the allowed state, the premises of Leu’s Theorem 3.4, and the stated directions of candidate inclusion and quantifier order. The reduction leaves the two 18-test core obligations for U8 and V8. The negative-192 result for U8 is outside the certificate replay described in this note.

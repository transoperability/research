# Attached-path stabilization in vertex fault tolerant zero forcing

B2AGI research note, written 5 December 2026. This edited excerpt records the
statement and proof used by the companion sharpness paper.

Let Q be a finite simple graph, let u and v be distinct vertices of Q, and
form G(r) by attaching a path from u to v with r new degree-two internal
vertices. The edge uv is allowed in Q. Let Z_k be the smallest seed-set
cardinality that still forces after any loss of at most k seeds, with
value +infinity when there is no such set. For all r,s >= 2k+1,
Z_k(G(r)) = Z_k(G(s)).

**Path constraints.** A fort is a nonempty vertex set such that every
vertex outside it has zero or at least two neighbors in it. A seed
set survives k losses exactly when it meets each fort in at least
t=k+1 vertices. A missed fort cannot be colored, and an incomplete
forcing closure leaves a fort of uncolored vertices.

Write the fort as its exterior part E and a binary membership word on
the attached path. Either the word and both endpoint memberships are
all zero (the inactive case), or the full word has no adjacent zeros
(the active case). This follows from the degree-two condition because
an internal zero must have equal neighboring bits. A run with adjacent
zeros propagates to both endpoints. In the inactive case the constraints
on E are independent of path length. In the active case an outside
endpoint has its adjacent internal vertex in the fort, so the constraints
on E are again independent of path length. The inside zeros are an
independent subset of the internal path with the first or last position
excluded when its corresponding endpoint is outside E.

Write C for exterior seeds and S for internal seeds, with m=|S|. Let
(a,b) indicate which endpoints are outside E. The fewest hits of an
active fort with exterior E is |C intersect E| + P(a,b). The term P is
m minus the largest independent set of seeded positions after excluding
the first or last position according to a or b. If m<r, let o count odd
seeded runs and let A,B indicate odd runs touching the left and right
end of the internal path. Distinct endpoint runs are disjoint and
P(a,b)=(m-o)/2+aA+bB. If all 2t-1 internal positions are seeded, the
four costs in order 00,10,01,11 are t-1,t,t,t, including t=1.

**Transfer.** Consider lengths r,s >= 2t-1 and a robust seed set at r.

1. If m>=2t and s>=2t, put 2t consecutive seeds on the new path. Every
   active cost is at least t. If s=2t-1, fill the path and add u to C
   if needed. For the only cost t-1, u belongs to E. In both cases
   exterior seeds are retained, so the inactive constraints still hold.
2. Suppose m<=2t-1 and the source is not a filled odd path. An empty internal
   seed set transfers unchanged. If m is even and both endpoint bonuses
   are present, put odd runs of lengths 1 and m-1 at opposite ends.
   Then the base is (m-2)/2 and both bonuses survive. If m is even and
   at most one bonus is present, put one even run, giving base m/2.
   In that case the old cost is at most m/2 since the number of odd
   runs is even. If m is odd, put one odd run against the old bonus
   when there was one, or either end when there were zero or two.
   With two old bonuses the source had at least three odd runs, so the
   extra unit in the base compensates for the lost bonus. If the target
   is fully filled by these m seeds, m=s=2t-1 and its four costs dominate
   those just specified. Retain C throughout.
3. Suppose r=m=2t-1. Copy the seed set when s=r. Otherwise call an
   active exterior E with exactly one endpoint vulnerable if it is
   disjoint from C. Both orientations cannot occur. If they did, the
   union of two realizing forts would be a fort with both endpoints
   in its exterior and no exterior seeds. A union is a fort because
   an outside vertex has either zero neighbors in both sets or at
   least two in one of them. Minimizing the internal hit at that
   exterior would then give t-1, a contradiction. The same t-1 cost
   already excludes any active exterior with both endpoints and no
   exterior seed. Put one odd run of length m at the end outside the
   vulnerable exterior, or either end if no vulnerable exterior exists.
   Its two low costs have at least one exterior seed whenever that
   exterior is feasible. The other two costs reach t. Retain C.

The transfer preserves robustness without increasing total seed count.
Applying it in both directions proves equality, including the case in
which no robust seed set exists.

The original note also gives a sharp k=1 example. The exterior is a
five-cycle on 0,...,4 with edges 03,04,12,14,23 and roots 0,1. At
r=2,3,4 the optima are 4,5,5. The companion paper treats k=2.

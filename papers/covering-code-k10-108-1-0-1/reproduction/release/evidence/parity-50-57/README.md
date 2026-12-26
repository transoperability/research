# Excluding the 50/57 parity split

This calculation applies to a radius-one cover of the 10-cube with 50 even centres and 57 odd centres. Translating by an odd word interchanges the parities. The calculation has no condition on the number of uncovered points in a coordinate half.

## Reduction to four inputs

Write (a(x),b(x)) for the numbers of centres at distances one and two from $x$, and $e(x)=a(x)+1_C(x)-1$. At an even noncentre $x$, each such centre covers two points of its unit ball, so $a(x)+b(x)\ge6$. Write $R=\sum_{x\text{ even},\,x\notin C}(a(x)+b(x)-6)$ and $K=\sum_{y\text{ odd}}\binom{e(y)}2$. Counting distance-one incidences and distance-two ordered pairs gives $R+K=3$. In detail, if $D$ counts distance-one centre pairs and $L$ counts ordered pairs of even centres at distance two, then $R=51(50)+10(57)-3072-D-L$ and $L=10(50)-D-(512-57)+K=45-D+K$. The second formula uses the two common neighbours of each unordered distance-two pair and accounts for coverage of every odd noncentre.

At least $5-K\ge2$ even centres are isolated from the other centres at both distances one and two, since $D+L=45+K$ bounds the number of nonisolated even centres. Translate one isolated centre to zero. The distance-two shell contains only noncentres. If (T,Q) are the numbers of weight-three and weight-four centres, its slack sum is (3T+6Q-225), so the sum is either 0 or 3. If every isolated centre has shell slack 3, then $R=3$, $K=0$, and every isolated centre is at distance two from any fixed even noncentre of positive slack. Relative to that noncentre, these centres are pairwise disjoint two-subsets of ten coordinates. At least five exist, so they partition the coordinates. Each distance-one neighbour of the noncentre is then adjacent to an isolated centre and cannot itself be a centre. The noncentre would be uncovered. Thus an isolated centre with shell slack zero exists.

In a zero-slack shell, each pair of coordinates occurs in one or two weight-three centres. The lower bound comes from covering the pair. The upper bound follows from the sum of excesses on its unit ball, which is $2-t_P$ when the pair occurs $t_P$ times. The coordinate counts $(t_i,q_i)$ of weight-three and weight-four centres satisfy $2t_i+3q_i=45$, by summing the pair counts through $i$. Thus $t_i\in\{6,9\}$. The graph of twice-used pairs has degrees 3 or 9. The number of degree-nine vertices is odd, from $4Q=110-2|\{i:t_i=9\}|$, and is either 1 or 3. With one such vertex, the other nine form cycles of lengths $9$, $3+6$, $4+5$, or $3+3+3$. With three such vertices there are no other twice-used pairs.

For every pair $P$, the excesses on the weight-three points containing $P$ sum to $2-t_P$. In particular any such excess is 0 or 1. Thus the once-used pairs decompose exactly into triangles at the weight-three points with excess 1. In the $4+5$ case the 20 cross edges of those two blocks would need at least ten triangles, because their within-block complementary graphs have no triangles. There are only 27 once-used edges, allowing nine triangles. The other four cases have one decomposition orbit each, with labelled counts 2, 6, 12 and 30. The generator enumerates these decompositions and checks the orbit assertion. It uses a representative to specify the excess at every weight-three point.

The four regenerated inputs include the original covering conditions and the parity and local slack consequences. The row audit rebuilds the covering and auxiliary rows from Hamming distances, and checks each orbit's pair and triangle rows. The integer consumer binds the inputs by SHA-256 and checks 24, 5, 7 and 1 leaves in the respective types. It verifies nonnegative inequality multipliers, exact contradictions and disjoint full branching coverage. Dropping or duplicating a leaf in the largest branch is a negative control.

## Auxiliary inequalities

If an odd point had excess at least 2, the budget $K\le3$ would give it excess at most 3. It would then have at least six even noncentre neighbours. Each would spend at least one unit of $R$, since its unit ball has at least two excess incidences. Thus every odd point is covered at most twice.

The distance-two graph on even centres is a matching. If two edges meet and the two flipped coordinate pairs intersect, one odd point has three covers. If the pairs are disjoint, four doubly covered odd neighbours of the common centre give four cross-pairs. Their other even common neighbours are distinct noncentres, since a centre there would give a third cover at an odd point. Each spends at least one unit of $R$. Thus an even centre has $b(x)\le1$. Its $k=a(x)+2b(x)$ doubly covered odd neighbours give $\binom{k}{2}$ distinct other even common neighbours, precisely $b(x)$ of which are centres. The rest spend at least one unit of $R$ each, so $\binom{k}{2}-b(x)\le3$ and $k\le3$.

If the matching has $m$ edges and $m_i$ cross coordinate $i$, deleting one endpoint per edge within the two faces leaves $50-m+m_i$ centres. Each face now gives a length-nine distance-four code, of size at most 20 by Best et al., Theorem 6. Hence $m_i\le m-10$. Summing with $\sum_i m_i=2m$ gives $m\ge13$. Each edge accounts for two distinct doubly covered odd points, and the total excess in the odd layer is 45, so $m\le22$. This gives the bounds 26 to 44 on the indicators for odd points next to two even centres.

At an even noncentre, $a(x)+2b(x)\ge10$ because the ten distance-one targets must be covered. Each distance-one centre contributes one incidence and each distance-two centre two. Together with $a(x)\ge1$, this gives $4\le b(x)\le5$ when slack is zero. The other base rows express local coverage, unary slack, and the total even slack 3.

## Replay

From this directory with Python 3.10 or later, with assertions enabled:

```sh
work=$(mktemp -d)
python3 -B build_refined_zero.py "$work"
python3 -B audit_opb_v01.py base.opb "$work"
python3 -B check_certs_v02.py "$work" .
```

The expected final line is `REFINED1_EXACT_COMPLETE`. The row audit verifies that each certificate input is obtained from the stated base constraints and the classified shell.

For the transfer back to a coordinate cut, the centre map is $F_j$ and the target map is $F_j+e_j$, as in the manuscript. The six cells using this route in the recorded proof are ((50,42),(50,44),(50,46),(50,48),(50,50),(50,52)). All 22 cells with $c=50$ are in its mathematical scope.

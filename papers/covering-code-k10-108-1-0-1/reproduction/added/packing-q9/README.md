# Early exclusions for 30 cells

## Packing exclusions

The input is the set of equivalence-class representatives for binary
length-9 codes of minimum distance at least 3 and sizes 36 through 40,
from the authors' electronic supplement to Östergård, Baicheva and Kolev
(IEEE Transactions on Information Theory 45, 1999, 1229–1231).
Kolev's dissertation, §2.3, Table 1, printed p. 39, records
the classification counts 19502, 732, 58, 3 and 1 for these sizes. The
maximum 40 follows from the upper bound in the dissertation, preceding
§2.3, and the construction by Best. Parity extension and puncturing
identify A(9,3) and A(10,4).

- [Article and bibliographic details](https://doi.org/10.1109/18.761273)
- [Authors' electronic supplement](https://users.aalto.fi/~pat/72.html)
- [Kolev's dissertation, §2.3, Table 1](https://www.math.bas.bg/omi/IMIdocs/ZRASRB/docs/Emil_Kolev/item10_disertation.pdf)
- [Best's construction and upper-bound context](https://ir.cwi.nl/pub/6831/6831D.pdf)

For c centres in a half-cube and u uncovered vertices, write
ℓ = 10c + u − 512 for the overlap counted with multiplicity. Every
pair of cube vertices at distance 1 or 2 shares exactly two points
between its radius-one balls. Repeatedly deleting a centre whose ball
meets another therefore leaves a distance-3 packing, which can be
extended within the original centre set to a maximal such packing P
of size k ≥ c − floor(ℓ/2). By A(9,3)=40, k ≤ 40.

The balls about P are disjoint. An added centre whose ball meets r
of those balls contributes 2r to overlap inside their union, and
maximality gives r ≥ 1. Let α_k be the largest size of a distance-3
set of additional centres that meet just one packing ball each.
If two such additional balls meet, they share at least one point
outside the packing union. For different parents this follows
because the parent balls are disjoint. For a common parent p, the
intersection of an additional ball with the ball of p is a two-point
set that determines the additional centre. Two distinct additional
centres therefore cannot share both of their common points inside
that parent ball. Deleting either centre of an intersecting pair
decreases the outside overlap by at least one. When no pair is
left there are at most α_k centres of this kind.

Writing m₁ for the number of added centres meeting one ball and m₂
for the remainder gives
ℓ ≥ 2m₁ + 4m₂ + max(0,m₁−α_k)
≥ 2(c−k) + max(0,c−k−α_k).
The catalogue replay computes α_k for each k; the cell arithmetic
uses the minimum of this lower bound over all admissible k.

From this directory, fetch the five author-hosted files and verify
their SHA-256 hashes, then replay the catalogue and cell checks.

```sh
python3 -I fetch_catalogues.py
python3 -B verify_packing_independent.py > reproduced-packing.log
cmp PACKING_UPPER.log reproduced-packing.log
python3 -I check_cells.py reproduced.tsv
cmp COVERED_CELLS.tsv reproduced.tsv
```

Completeness of the published classification is an input to the proof. The package
includes the previous replay and an independent computation of the
same bounds.

## Cell (53,8)

Adding the eight uncovered points to the 53 centres would give a
radius-one covering of the 9-cube with 61 words. The published
K₂(9,1)=62 excludes this cell by Proposition 4(ii) of the manuscript.

- [Östergård and Blass, optimal radius-one coverings of the 9-cube](https://doi.org/10.1109/18.945268)

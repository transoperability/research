import csv
from fractions import Fraction as Q
from math import log
from pathlib import Path
from statistics import median


def require(condition, label):
    if not condition:
        raise SystemExit("FAIL " + label)


for hours, low, high in ((1011, 3108.667, 3108.668), (1500, 4612, 4613)):
    require(low < hours * log(0.8) / log(0.93) < high, "endpoint crossing")
c, b = Q(4, 5), Q(93, 100)
lo, hi = Q("0.961245"), Q("0.961246")
require((lo-c)**2 < (1-c)*(b-c) < (hi-c)**2, "moment threshold")
for a in (Q(95, 100), lo, hi):
    r = (a-b)/(1-a)
    p = (b-a*a)/(1-2*a+b)
    require(p+(1-p)*r == a and p+(1-p)*r*r == b, "extremal reconstruction")

with Path(__file__).with_name("benchmarks.csv").open(newline="") as stream:
    data = list(csv.DictReader(stream))
censored = [r for r in data if r["method"] == "ifr" and not r["crossing"]]
violations = sum(Q(r["upper"]) < Q(r["last_time"]) for r in censored)
require((len(censored), violations) == (111, 34), "censored cases")
for method, coverage, width, mean in (("cm", 17, 1533, 9216), ("exp", 13, 518, 5437),
                                      ("linear", 14, 463, 5722)):
    hits, widths, scores = 0, [], []
    for row in data:
        if row["method"] != method:
            continue
        l, u, y = (Q(row[key]) for key in ("lower", "upper", "crossing"))
        hits += l <= y <= u
        widths.append(u-l)
        scores.append(u-l+10*max(l-y, y-u, 0))
    require((len(widths), hits, round(100*median(widths)), round(100*sum(scores)/len(scores)))
            == (33, coverage, width, mean), "matched interval summaries")
print("PASS endpoint=2 moment=3 censored=34/111 matched=33")

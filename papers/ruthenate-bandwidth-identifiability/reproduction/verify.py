from fractions import Fraction as Q
from math import acos, degrees, pi, sqrt


def require(condition, label):
    if not condition:
        raise SystemExit("FAIL " + label)


sr, ca, radius = Q("2.8"), Q("2.4"), Q("0.2")
require(sr-radius == ca+radius == Q("2.6"), "overlap")
require(sr-Q("0.199") > ca+radius, "subcritical disjointness")
for bandwidth, low, high in (("2.8",13.28252,13.28254), ("2.6",15.23517,15.23519),
                             ("2.4",17.04905,17.04908)):
    angle = degrees(acos(sqrt(Q(bandwidth)/Q("3.5"))))/2
    require(low < angle < high, "inverse angle")
require(0.10580 < 7*sqrt(3)*pi/360 < 0.10582, "local angular derivative")
w0, d, k, c, g, t0 = map(Q, ("7/2", "4/7", "5/9", "3/2", "7", "30"))
temp, band = t0+(g*k+c)*d*d, w0*(1-k*d*d)
rec_k = (w0-band)/(w0*d*d)
require((rec_k, (temp-t0)/(d*d)-g*rec_k) == (k,c), "two-observable inverse")
print("PASS overlap=1 disjoint_control=1 angle_conversion=3 inverse=1")

from fractions import Fraction as Q
from math import log, sqrt


def require(condition, label):
    if not condition:
        raise SystemExit("FAIL " + label)


r1, r2 = Q(2), Q(3)
a = r1*r2/(r1+r2)
b = r1*r2*(r1+r2)/(r1*r1+r1*r2+r2*r2)
r_star = (a+b)/2
speed1, speed2 = (r1-r_star)/r1**2, (r2-r_star)/r2**2
require(speed2 > speed1 and speed2/r2 < speed1/r1, "opposed focusing")
require(0.565825 < (sqrt(2)-1)/(sqrt(3)-1) < 0.565827, "geometry ratio")
for u, low in ((0.9, 1.47), (0.99, 2.64), (0.999, 3.79)):
    require(log((1+u)/(1-u))/2 > low, "simple zero time")
p1, p2, q1, q2 = Q(6, 5), Q(1), Q(1), Q(1)
d = (p1*q2-p2*q1)/(p1*q2+p2*q1)
require(d == Q(1, 11) and p1*(1-d)*q2 == p2*(1+d)*q1, "drift witness")

# In normalized units u(t)=t-t^2/4 solves u'=sqrt(1-u) until t=2.
for t in map(Q, ("0", "1/2", "1", "3/2", "2")):
    u, du = t-t*t/4, 1-t/2
    require(du >= 0 and du*du == 1-u and (u == 1) == (t == 2), "finite-time control")
print("PASS opposed_focus=1 geometry=1 time_thresholds=3 drift=1 finite_time_control=5")

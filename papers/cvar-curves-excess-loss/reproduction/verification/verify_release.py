from fractions import Fraction as F


def check(condition):
    if not condition:
        raise ValueError('exact replay failed')


def moment(law, k):
    return sum(w * x**k for x, w in law)


def endpoint(a, b, variance):
    x = -variance / b
    p = -x / (b-x)
    return [(x, 1-p), (b, p)]

def upper_tail(law, tail):
    mass, value = tail, 0
    for x,p in sorted(law,reverse=True):
        accepted = min(mass,p)
        value += accepted*x
        mass -= accepted
    return value/tail


def threshold_value(law, tail):
    return min(c+sum(p*max(0,x-c) for x,p in law)/tail for c,_ in law)


atomic = [(F(1,4),F(1,2)),(F(1,2),F(1,4)),(F(1),F(1,4))]
bernoulli = [(F(0),F(3,4)),(F(1),F(1,4))]
for beta in (F(1,4),F(1,2),F(3,4),F(7,8),F(15,16)):
    tail=1-beta
    check(upper_tail(atomic,tail) == threshold_value(atomic,tail))
    check(threshold_value(bernoulli,tail) == min(1,F(1,4)/tail))
check(moment(endpoint(F(1,4),F(3,4),F(1,8)),3)==F(7,96))
check(-moment(endpoint(F(3,4),F(1,4),F(1,8)),3)==F(1,32))
print('RELEASE_REPLAY_PASS')

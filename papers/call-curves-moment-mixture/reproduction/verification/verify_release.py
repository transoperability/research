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

law = [(F(85), F(1,2)), (F(95), F(1,2))]
for strike in range(80,121,2):
    price = sum(w*max(0,s-strike) for s,w in law)
    normalized = sum(w*max(0, (s-80)/40 - F(strike-80,40)) for s,w in law)
    check(price == 40*normalized)
alpha, l, u = F(37501,100000), -F(49,100), F(1,2)
uniform = [(u**(k+1)-l**(k+1))/((k+1)*(u-l)) for k in range(4)]
target = (1,0,F(1,8),F(3,160))
r = [value-alpha*m for value,m in zip(target,uniform)]
t = (r[3]-r[1]/4)/(r[2]-r[0]/4)
nodes = [-F(1,2),t,F(1,2)]
weights = []
for i,x in enumerate(nodes):
    y,z = [v for j,v in enumerate(nodes) if i!=j]
    weights.append((r[2]-(y+z)*r[1]+y*z*r[0])/((x-y)*(x-z)))
check(alpha>F(3,8) and nodes[0]<t<nodes[2] and min(weights)>0)
check(all(moment(zip(nodes,weights),k)+alpha*uniform[k] == target[k] for k in range(4)))
print('RELEASE_REPLAY_PASS')

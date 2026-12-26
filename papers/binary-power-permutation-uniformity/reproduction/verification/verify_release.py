
from collections import Counter
from math import gcd


def table(n, poly):
    q = 1 << n
    t, exponents = 1, []
    for _ in range(q-1):
        exponents.append(t)
        t <<= 1
        if t & q:
            t ^= poly
    if t != 1 or set(exponents) != set(range(1,q)):
        raise ValueError('field multiplicative cycle incomplete')
    return exponents, {x:i for i,x in enumerate(exponents)}


def multiply(a, b, q, poly):
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & q:
            a ^= poly
    return result


def direct_power(a, d, q, poly):
    result = 1
    while d:
        if d & 1:
            result = multiply(result,a,q,poly)
        a = multiply(a,a,q,poly)
        d >>= 1
    return result


def maximum_fiber(images):
    return max(Counter(x ^ images[i^1] for i,x in enumerate(images)).values())


expected = {
    4: (0x13,2,[7]),
    6: (0x43,6,[5,13,31]),
    8: (0x11d,16,[127]),
    10: (0x409,60,[5,13,17,29,79,103,149,181,205,223,247,367,511]),
}
for n,(poly,count,reps) in expected.items():
    q = 1<<n
    exp, logs = table(n,poly)
    units = {d for d in range(1,q-1) if gcd(d,q-1)==1}
    minima, checked = [], 0
    while units:
        d = min(units)
        orbit = {d*(1<<i)%(q-1) for i in range(n)}
        if len(orbit)!=n or not orbit <= units:
            raise ValueError('invalid orbit partition')
        units -= orbit
        checked += 1
        values = [0]+[exp[(logs[x]*d)%(q-1)] for x in range(1,q)]
        du = maximum_fiber(values)
        if du<4:
            raise ValueError(f'below expected minimum: {(n,d,du)}')
        if du==4:
            minima.append(d)
    if (checked,minima)!=(count,reps):
        raise ValueError((n,checked,minima))
    if n==10:
        for d in (5,13,1022):
            direct=[direct_power(x,d,q,poly) for x in range(q)]
            lookup=[0]+[exp[(logs[x]*d)%(q-1)] for x in range(1,q)]
            if direct!=lookup or maximum_fiber(direct)!=4:
                raise ValueError((n,d))
    print(f'n={n} orbits={checked} minimum=4')
print('RELEASE_REPLAY_PASS')

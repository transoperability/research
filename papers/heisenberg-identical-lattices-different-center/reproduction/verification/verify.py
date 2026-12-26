"""Direct prime-field census for the Heisenberg-extension examples."""
from itertools import combinations, product
from math import prod


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def gaussian(n, k, q):
    if not 0 <= k <= n:
        return 0
    num = den = 1
    for j in range(k):
        num *= q**(n-j)-1
        den *= q**(k-j)-1
    return num // den


def rref_subspaces(n, q):
    for k in range(n+1):
        for pivots in combinations(range(n), k):
            free = [(i,j) for i,p in enumerate(pivots)
                    for j in range(p+1,n) if j not in pivots]
            for values in product(range(q), repeat=len(free)):
                rows = [[int(j == p) for j in range(n)] for p in pivots]
                for (i,j),v in zip(free,values):
                    rows[i][j] = v
                yield rows, pivots


def contains(v, rows, pivots, q):
    return all((value - sum(v[p]*row[j] for p,row in zip(pivots,rows))) % q == 0
               for j,value in enumerate(v))


def field(modulus, q):
    degree = len(modulus)
    zero = (0,) * degree
    one = (1,) + (0,) * (degree - 1)
    generator = (0, 1) + (0,) * (degree - 2)

    def add(a, b):
        return tuple((x + y) % q for x, y in zip(a, b))

    def scale(a, scalar):
        return tuple(x * scalar % q for x in a)

    def mul(a, b):
        terms = [0] * (2 * degree - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                terms[i + j] += x * y
        for i in range(len(terms) - 1, degree - 1, -1):
            for j, coefficient in enumerate(modulus):
                terms[i - degree + j] -= terms[i] * coefficient
        return tuple(x % q for x in terms[:degree])

    def power(a, n):
        value = one
        while n:
            if n & 1:
                value = mul(value, a)
            a = mul(a, a)
            n //= 2
        return value

    # A finite commutative quotient is a field exactly when all nonzero
    # elements are units. Fermat's identity is checked directly here.
    for a in product(range(q), repeat=degree):
        if a != zero:
            require(power(a, q**degree - 1) == one, "Quotient is not a field")
    return zero, one, generator, add, scale, mul, power


def structure(q, modulus, central_action):
    degree = len(modulus)
    zero, one, generator, add, scale, mul, power = field(modulus, q)
    q_mid = q ** (degree // 2)
    c = next(
        a for a in product(range(q), repeat=degree)
        if a != zero and power(a, q_mid) == scale(a, -1)
        and len({power(a, q**j) for j in range(degree)}) == degree
    )
    alpha = scale(add(scale(one, central_action), c), pow(2, -1, q))
    require(len({power(alpha, q**j) for j in range(degree)}) == degree, "Reducible action")
    units = [power(generator, j) for j in range(degree)]

    def omega(x, y):
        z = mul(mul(c, x), power(y, q_mid))
        value = zero
        for _ in range(degree):
            value = add(value, z)
            z = power(z, q)
        require(value[1:] == zero[1:], "Trace did not land in the base field")
        return value[0]

    action = [mul(alpha, u) for u in units]
    form = [[omega(u, v) for v in units] for u in units]
    require(all(form[i][i] == 0 for i in range(degree)), "Nonalternating form")
    for i, u in enumerate(units):
        for j, v in enumerate(units):
            require((omega(action[i], v) + omega(u, action[j]) - central_action * form[i][j]) % q == 0, "Derivation compatibility")

    def bracket(u, v):
        ux, vx = u[1:-1], v[1:-1]
        x = [sum(ux[i] * action[i][j] for i in range(degree)) % q for j in range(degree)]
        y = [sum(vx[i] * action[i][j] for i in range(degree)) % q for j in range(degree)]
        z = sum(ux[i] * form[i][j] * vx[j] for i in range(degree) for j in range(degree))
        z += central_action * (u[0] * v[-1] - v[0] * u[-1])
        return (0, *((u[0] * b - v[0] * a) % q for a, b in zip(x, y)), z % q)

    expected_trace = ((degree // 2) + 1) * central_action % q
    require((sum(action[i][i] for i in range(degree)) + central_action) % q == expected_trace, "Trace mismatch")
    return bracket


def expected(q, m):
    dim = 2*m + 2
    def iso(k):
        if not 0 <= k <= m:
            return 0
        return prod(q**(2*m-i)-q**i for i in range(k)) // prod(q**k-q**i for i in range(k))
    sub = [gaussian(dim-2, k-1, q) + q**k * iso(k) for k in range(dim)]
    sub[1] += q**(dim-1)
    sub[2] += q**(dim-2)
    sub.append(1)
    ideal = [int(k in {0, 1, dim-1, dim}) for k in range(dim+1)]
    return sub, ideal


def census(q, dimension, bracket):
    units = [[int(i == j) for i in range(dimension)] for j in range(dimension)]
    sub = [0] * (dimension + 1)
    ideal = [0] * (dimension + 1)
    visited = 0
    membership = bytearray()
    pair_bracket_cache = {}

    def lookup(x, y):
        key = tuple(x), tuple(y)
        value = pair_bracket_cache.get(key)
        if value is None:
            value = bracket(x, y)
            pair_bracket_cache[key] = value
        return value

    for rows, pivots in rref_subspaces(dimension, q):
        visited += 1
        k = len(pivots)
        is_subalgebra = all(contains(lookup(x, y), rows, pivots, q) for x, y in combinations(rows, 2))
        is_ideal = is_subalgebra and all(
            contains(lookup(x, y), rows, pivots, q) for x in rows for y in units
        )
        sub[k] += is_subalgebra
        ideal[k] += is_ideal
        membership.append(is_subalgebra + 2 * is_ideal)
    require(visited == sum(gaussian(dimension, k, q) for k in range(dimension + 1)), "Incomplete subspace census")
    center_size = sum(
        all(not any(lookup(x, y)) for y in units)
        for x in product(range(q), repeat=dimension)
    )
    return sub, ideal, center_size, visited, membership


def run():
    q = 3
    total = 0
    for modulus in ((1, 0), (2, 1, 0, 0)):
        dim = len(modulus) + 2
        wanted = expected(q, len(modulus) // 2)
        memberships = []
        for central_action in (0, 1):
            bracket = structure(q, modulus, central_action)
            sub, ideals, size_of_center, visited, membership = census(q, dim, bracket)
            memberships.append(membership)
            require((sub, ideals) == wanted, ("Counts disagree", modulus, central_action, sub, ideals))
            require(size_of_center == (1 if central_action else q), "Center mismatch")
            total += visited
        require(memberships[0] == memberships[1], "Memberships differ")
        print(f"q={q} n={dim} subalgebras={wanted[0]} ideals={wanted[1]} center_dimensions=1,0")
    print(f"HEISENBERG_CENTER_PASS direct_censuses=4 subspaces_examined={total} center_checks=4/4 lattice_checks=2/2")


if __name__ == "__main__":
    run()

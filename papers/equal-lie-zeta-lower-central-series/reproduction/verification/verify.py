#!/usr/bin/env python3
"""Direct prime-field enumeration for small members of the equal-zeta family."""
from itertools import combinations, product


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


def direct_counts(q, r, second, trace, constant):
    def action(v):
        if second:
            return (0, -constant*v[2], v[1] + trace*v[2], *v[3:])
        return (v[1], v[2], 0, *v[3:])

    def bracket(x,y):
        ax, ay = action(x[1:]), action(y[1:])
        return (0, *(x[0]*b-y[0]*a for a,b in zip(ax,ay)))

    n=r+4
    units=[[int(i==j) for i in range(n)] for j in range(n)]
    subalgebras=[0]*(n+1)
    ideals=[0]*(n+1)
    for rows,pivots in rref_subspaces(n,q):
        k=len(pivots)
        if all(contains(bracket(x,y), rows, pivots, q) for x,y in combinations(rows,2)):
            subalgebras[k]+=1
            if all(contains(bracket(x,y), rows, pivots, q) for x in rows for y in units):
                ideals[k]+=1
    return subalgebras,ideals


def expected_counts(q,r):
    m=r+3
    invariant=[sum(gaussian(r,k-j,q) for j in range(4)) for k in range(m+1)]
    subalgebras=[gaussian(m,k,q)+q**(m-k+1)*invariant[k-1] for k in range(1,m+2)]
    ideals=invariant+[1]
    ideals[m]+=q
    return [1]+subalgebras,ideals


def main():
    cases=((2,0),(2,1),(2,2),(3,0),(3,1),(5,0))
    for q,r in cases:
        trace=(-r)%q or 1
        constant=next(c for c in range(1,q)
                      if all((x*x-trace*x+c)%q for x in range(q)))
        require((r%q==0)!=((r+trace)%q==0), f"Trace did not separate at ({q},{r})")
        expected=expected_counts(q,r)
        for second in (False,True):
            result=direct_counts(q,r,second,trace,constant)
            require(result==expected, f"Subspace census differs at ({q},{r},{second}): {result}")
        print(f"q={q} n={r+4} subalgebras={expected[0]} ideals={expected[1]}")
    require(expected_counts(2,0)[1]==[1,1,1,3,1], "Dimension-four ideal check failed")
    print("DUAL_ZETA_PASS case_pairs=6 direct_censuses=12 trace_control=6/6")


if __name__ == "__main__":
    main()

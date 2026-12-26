"""Exact stage count certificates for the limiting tilted-geometric model."""
from fractions import Fraction as Q


def recovery(n, f, u):
    if u == 1:
        return Q(n - f + 1, n + 1)
    return (u**f - u**(n+1)) / (1 - u**(n+1))


def purity(n, f, u, beta):
    nd = recovery(n, f, beta*u)
    pr = recovery(n, f, u)
    return nd/(nd + pr/4)


def require(ok, label):
    if not ok:
        raise SystemExit(f"Failed: {label}")


def main():
    goal_r, goal_p = Q(19,20), Q(9999,10000)
    rows = [(Q(7,5),61,35,Q(13067,16384)), (Q(3,2),50,30,Q(6295,8192)),
            (Q(17,10),38,23,Q(11613,16384)), (Q(2),29,17,Q(2575,4096))]
    excluded = 0
    for beta, n_star, f_star, u_star in rows:
        for n in range(1, n_star):
            for f in range(1, n+1):
                low, high = Q(0), Q(32)
                require(recovery(n,f,beta*high) > goal_r, "initial upper bracket")
                for _ in range(30):
                    mid = (low+high)/2
                    if recovery(n,f,beta*mid) < goal_r:
                        low = mid
                    else:
                        high = mid
                require(recovery(n,f,beta*low) < goal_r <= recovery(n,f,beta*high),
                        "yield bracket")
                require(purity(n,f,low,beta) < goal_p, "purity exclusion")
                excluded += 1
        require(recovery(n_star,f_star,beta*u_star) > goal_r, "yield witness")
        require(purity(n_star,f_star,u_star,beta) > goal_p, "purity witness")
    print(f"STAGE_FLOORS_PASS excluded={excluded} witnesses={len(rows)} floors=61,50,38,29")


if __name__ == '__main__':
    main()

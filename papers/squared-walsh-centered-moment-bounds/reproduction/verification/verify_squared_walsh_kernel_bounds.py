"""Exact replay for squared Walsh and centered stochastic kernels."""
from fractions import Fraction as F


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def transpose(a):
    return tuple(zip(*a))


def multiply(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in transpose(b)) for row in a)


def subtract(a,b):
    return tuple(tuple(x-y for x,y in zip(row,other)) for row,other in zip(a,b))


def parity(x):
    return x.bit_count() % 2


def main():
    s = (1, 0, 2, 3, 4, 5, 6, 7)
    n = len(s)
    W = tuple(tuple(sum((-1)**(parity(a & x)+parity(b & s[x])) for x in range(n))
                    for b in range(n)) for a in range(n))
    Q = tuple(tuple(F(x*x,n*n) for x in row) for row in W)
    check(all(sum(row)==1 for row in Q+transpose(Q)), "stochasticity")
    check(Q[0][0]==1 and not any(Q[0][1:]) and not any(row[0] for row in Q[1:]), "isolated constant mode")
    P = tuple(row[1:] for row in Q[1:])
    d = n-1
    U = tuple((F(1,d),)*d for _ in range(d))
    A = subtract(P,U)
    C = multiply(A,transpose(A))
    check(C==subtract(multiply(P,transpose(P)),U), "centered Gram")
    check(multiply(A,A)==subtract(multiply(P,P),U), "centered product")
    C2 = multiply(C,C)
    check(sum(C2[i][i] for i in range(d))==sum(x*x for row in C for x in row)>0, "second trace power")
    u = F(1,d)
    for row in P:
        M = max(row)-u
        c = 10*u**3+10*u**2*M+5*u*M**2+M**3
        check(sum(x**5 for x in row)<=u**4+c*(sum(x*x for x in row)-u), "centered fifth moment")
    a,b=(F(3,4),F(1,4)),(F(1,4),F(3,4))
    check(all(sum(x**k for x in a)==sum(y**k for y in b) for k in range(1,9)), "identical moments")
    check(sum(x*x for x in a)==F(5,8) and sum(x*y for x,y in zip(a,b))==F(3,8), "alignment contrast")
    print("WALSH_KERNEL_BOUNDS_PASS permutation=8 centered_block=7 alignment=PASS")


if __name__ == "__main__":
    main()

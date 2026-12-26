"""Check the newly included positive-index boundary for step-four collisions."""
from math import comb
def weight(n,i):
    return (n-2*i)*comb(n,i)//n
tested = 0
for n in range(9,1000,2):
    high = n//2
    lo = high-4
    q = n-2*lo-4
    if q!=5 or weight(n,lo)==weight(n,high):
        raise SystemExit(f"Odd endpoint mismatch: {n}")
    tested += 1
print(f"{tested} odd endpoint cases checked")

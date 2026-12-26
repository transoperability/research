"""Check the exact one-step speedup comparison for heterogeneous prefixes."""
from fractions import Fraction as Q
from itertools import accumulate, product
from operator import mul

checks=0
for prefix in product((Q(0),Q(1,3),Q(2,3),Q(1)),repeat=4):
    q=(Q(1),*accumulate(prefix,mul))
    for linear_cost in (Q(0),Q(1,10),Q(1,2),Q(1)):
        cost=lambda k: linear_cost*k
        for k in range(4):
            y=sum(q[:k+1])
            old=y/(1+cost(k))
            new=(y+q[k+1])/(1+cost(k+1))
            delta=q[k+1]*(1+cost(k))-y*(cost(k+1)-cost(k))
            if (new>old)!=(delta>0) or (new==old)!=(delta==0):
                raise ValueError((prefix,linear_cost,k))
            checks+=1
print(f"Exact marginal comparison: {checks} cases")

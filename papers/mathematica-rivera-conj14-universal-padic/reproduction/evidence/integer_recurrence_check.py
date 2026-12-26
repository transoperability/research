"""Independent integer-coefficient replay for the signed-root valuation law."""
from math import factorial

def valuation(x,p):
    if x==0:
        return None
    count=0
    while x%p==0:
        count+=1
        x//=p
    return count

maximum=480
factorials=[factorial(n) for n in range(maximum+1)]
cases=0
modes={"odd_prime":0,"binary_even_k":0,"binary_odd_k":0}
for k in range(1,61):
    divisors=[d for d in range(1,k+1) if k%d==0]
    signed=[1]
    for c in range(1,maximum+1):
        total=0
        for d in divisors:
            if d>c:
                break
            coefficient=factorials[c-1]//factorials[c-d]
            total+=(1 if d%2 else -1)*coefficient*signed[c-d]
        signed.append(total)
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        power=valuation(k,p)+1
        step=p**power
        for n in range(1,maximum//step+1):
            for remainder in (0,1):
                c=n*step+remainder
                if c>maximum:
                    continue
                claimed=valuation(factorials[c],p)-n*power-valuation(factorials[n],p)
                measured=valuation(signed[c],p)
                if measured!=claimed:
                    raise SystemExit(f"Mismatch k={k}, p={p}, c={c}, predicted={claimed}, observed={measured}")
                cases+=1
                mode="odd_prime" if p!=2 else "binary_even_k" if k%2==0 else "binary_odd_k"
                modes[mode]+=1
print("PASS",cases,modes)

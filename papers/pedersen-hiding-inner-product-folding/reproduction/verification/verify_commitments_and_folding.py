from collections import Counter

q,p,g,h=83,167,4,9
if pow(g,q,p)!=1 or pow(h,q,p)!=1 or g==1 or h==1:
    raise SystemExit("Invalid toy subgroup elements")
reference=Counter(pow(h,r,p) for r in range(q))
for m in range(q):
    distribution=Counter(pow(g,m,p)*pow(h,r,p)%p for r in range(q))
    if distribution!=reference or len(distribution)!=q:
        raise SystemExit("Hiding distribution mismatch")

def dot(a,b):
    return sum(x*y for x,y in zip(a,b)) % q

for seed in range(24):
    a=[(7*i+11*seed+3)%q for i in range(8)]
    b=[(i*i+9*seed+6)%q for i in range(8)]
    for depth in range(3):
        mid=len(a)//2
        left_a,right_a=a[:mid],a[mid:]
        left_b,right_b=b[:mid],b[mid:]
        x=2+(seed+depth)%41
        y=pow(x,-1,q)
        rhs=(dot(a,b)+x*x*dot(left_a,right_b)+y*y*dot(right_a,left_b))%q
        a=[(x*u+y*v)%q for u,v in zip(left_a,right_a)]
        b=[(y*u+x*v)%q for u,v in zip(left_b,right_b)]
        if dot(a,b)!=rhs:
            raise SystemExit(f"Folding step failed at depth={depth}, seed={seed}")
    if len(a)!=1 or len(b)!=1:
        raise SystemExit("Dimension failed to halve")
print("PEDERSEN_IPA_ALGEBRA_PASS hiding_messages=83 folds=72")

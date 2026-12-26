from math import comb
# c_i = C(n-1,i) - C(n-1,i-1)
def cs(n):
    return [comb(n-1,i)-(comb(n-1,i-1) if i>0 else 0) for i in range(n+1)]

# Theorem 2: c_r = c_{r+1} iff (n-2r-1)^2 == n+1
bad=0; hits=0
for n in range(2,401):
    c=cs(n)
    for r in range(0,(n//2)):
        eq = (c[r]==c[r+1])
        crit = ((n-2*r-1)**2 == n+1)
        if eq!=crit: bad+=1; print("MISMATCH",n,r,c[r],c[r+1],crit)
        if eq and r < n//2-1: hits+=1
print("THM2 n<=400 violations",bad,"hits(r<floor(n/2)-1)",hits)

# Theorem 1A: parity vector b_i=i mod 2, non-mirror for odd n, 1-CI
badA=0
for n in range(3,202,2):
    c=cs(n); s=sum((i%2)*c[i] for i in range(n+1))
    if s!=0: badA+=1; print("THM1A fail",n,s)
print("THM1A odd n<=201 violations",badA, "| mirror? b0,bn=",(0%2,1))

# Theorem 1B: telescoping  sum_{i=0}^{m-1} c_i - c_m = 0 for n=3m
badB=0
for m in range(1,101):
    n=3*m; c=cs(n)
    s=sum(c[i] for i in range(m))-c[m]
    if s!=0: badB+=1; print("THM1B fail",m,s)
    # ratio C(3m-1,m)=2*C(3m-1,m-1)
    if comb(n-1,m)!=2*comb(n-1,m-1): badB+=1; print("ratio fail",m)
print("THM1B m<=100 violations",badB)

# quantitative: a(6t) >= T+2^{t+1}; exact at t=1 -> a(6)=20
a6=20; T6=2**(6//2+1); print("n=6: a=20 T=16 slack",a6-T6,"2^(t+1) t=1 ->",2**2)
# quadratic family: n=m^2-1, r=(m-2)(m+1)/2 gives c_r=c_{r+1}, and b_r=1,b_{n-r}=0 non-mirror
badQ=0; fam=[]
for m in range(3,60):
    n=m*m-1; r=(m-2)*(m+1)//2
    c=cs(n)
    if not (2*r < n and c[r]==c[r+1]): badQ+=1; print("Q fail",m,n,r)
    # 1-CI of vector b_r=1,b_{r+1}=0,b_{n-r-1}=1,b_{n-r}=0: sum = c_r - c_{r+1} = 0
    if c[r]-c[r+1]!=0: badQ+=1
    if n%6==2: fam.append(n)
print("THM2 family m<=59 violations",badQ,"| n=8,80,224,440 in list:",[x for x in fam if x in (8,80,224,440)])

if any((bad, badA, badB, badQ)) or hits != 18:
    raise SystemExit("Independent algebra check failed")

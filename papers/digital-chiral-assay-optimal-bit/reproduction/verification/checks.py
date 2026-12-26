"""Exact Taylor coefficients by direct Poisson/binomial atom enumeration."""
from fractions import Fraction as F
from math import comb,factorial
def need(ok):
    if not ok:raise ArithmeticError
def first(v):return next((i for i,b in enumerate(v) if b),len(v))
def prod(u,v):
    return [sum((u[j]*v[i-j] for j in range(i+1)),F(0)) for i in range(len(u))]
def over(u,v,n):
    # Coefficients of the quotient through requested order.
    j=first(v)
    need(first(u)>=j and j+n<len(u))
    ans=[]
    for i in range(n+1):
        ans.append((u[j+i]-sum(ans[k]*v[j+i-k] for k in range(i)))/v[j])
    return ans
def direct(a,e,c,bit):
    # Weights without common Poisson exponential. Differentiate at fixed flip probability.
    p=(1+e)/2
    L=4*a+10
    t=F(c,factorial(a))
    cells={}
    for s in range(a+2):
        for j in range(s+1):
            d=2*j-s
            y=int(d>=a)-int(d<=-a)
            b=bit(s)
            mass=comb(s,j)*p**j*(1-p)**(s-j)/factorial(s)
            U=(d-s*e)/(1-e**2)
            for key,shift,f in [(b,0,1),(b,a,-t),(1-b,a,t)]:
                if not f:continue
                A,B,C=cells.setdefault((y,key),[[F(0)]*L for _ in range(3)])
                A[s+shift]+=mass*f;B[s+shift]+=mass*f*U
                C[s+shift]+=mass*f*s;C[s+shift+1]-=mass*f
    n=a+1
    H=[[F(0)]*(n+1) for _ in range(3)]
    for A,B,C in cells.values():
        for k,v in enumerate([prod(B,B),prod(B,C),prod(C,C)]):
            vals=over(v,A,n)
            for i in range(n+1):H[k][i]+=vals[i]
    i=first(H[1]);j=first(H[2])
    need(j<=a and i>=a)
    # Schur correction contributes to order a+1 only if 2i-j <= a+1.
    correction=[F(0)]*(n+1)
    if 2*i-j<=n:
        m=n-2*i+j
        need(i+m<=n and j+m<=n)
        x=over(prod(H[1][i:],H[1][i:]),H[2][j:],m)
        correction[2*i-j:]=x
    return H[0],[v-w for v,w in zip(H[0],correction)]
def theory(a,e,c):
    p=(1+e)/2;q=1-p
    S=lambda n:p**n+q**n
    D=lambda n:p**n-q**n
    r=1-S(a);l=a*D(a-1)/2;B=a*a*S(a-2)/4
    k=l/r;v=1-S(a+1);h=(a+1)*D(a)/(2*v)
    low=v*h*h
    high=S(a-1)/4+v*(h-k)**2
    W=a*D(a-1)/r*((1-a*p*q*S(a-1)/r)*D(a-1)/S(a-1)+(a+1)*e)
    need(4*(high-low)==S(a-1)*(1-W))
    return B,B+l*l/(r+c),B+l*l*(1-c)/(r+S(a)*c),low,high,W
tests=0
for a in range(2,7):
    for e in [F(1,7),F(1,2),F(4,5)]:
        for c in [F(0),F(1,2),F(1),F(2)]:
            B,K,U,low,high,_=theory(a,e,c)
            for label in range(2):
                info=direct(a,e,c,lambda s:int(s==a or (s==a+1 and label)))
                need(info[0][a]*factorial(a)==K and info[1][a]*factorial(a)==U)
                if c==0:
                    full=direct(a,e,c,lambda s:s)
                    for i in [0,1]:
                        need((full[i][a+1]-info[i][a+1])*factorial(a+1)==(high if label else low))
                tests+=1
            occ=direct(a,e,c,lambda s:int(s>0))
            need(occ[0][a]*factorial(a)==B and occ[1][a]*factorial(a)==B)
            tests+=1
print('exact binomial series cases',tests)
for a in [2,3,4,5,10,20,50]:
    l,h=F(0),F(1)
    for i in range(28):
        z=(l+h)/2
        if theory(a,z,0)[-1]<1:l=z
        else:h=z
    if a==2:need(l*l<F(1,13)<h*h)
    print('a',a,'critical excess times 1e7 bracket',l*10**7//1,-(-h*10**7//1))

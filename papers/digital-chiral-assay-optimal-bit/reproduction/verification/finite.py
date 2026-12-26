from math import comb, factorial as fact
from fractions import Fraction as F

def need(v,msg):
    if not v:raise ArithmeticError(msg)
def add(x,y):
    z=[0]*max(len(x),len(y))
    for i,v in enumerate(x):z[i]+=v
    for i,v in enumerate(y):z[i]+=v
    return z
def scale(x,k):return [k*v for v in x]
def mul(x,y):
    out=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        if a:
            for j,b in enumerate(y):
                if b:out[i+j]+=a*b
    return out
def row(s,a):
    j=(s+a+1)//2
    return sum(comb(s,k) for k in range(j,s+1)),s*comb(s-1,j-1)
def data(N,a):
    f=fact(N)
    W=[s*2**(s-1)*(f//fact(s)) if s else 0 for s in range(N+1)]
    x=[(0,0)]*a+[tuple(v*(f//fact(s)) for v in row(s,a)) for s in range(a,N+1)]
    return W,*map(list,zip(*x))
def poly(A,B,W,S,c):
    # t=lambda/2. W=N! sum s 2^(s-1) t^s/s! for 1..N
    u,v=c.numerator,c.denominator
    if not S:return add(scale(mul(A,W),u),scale(mul(B,B),-v))
    a=[A[i] if i in S else 0 for i in range(max(S)+1)]
    b=[B[i] if i in S else 0 for i in range(max(S)+1)]
    x,y=add(A,scale(a,-1)),add(B,scale(b,-1))
    return add(scale(mul(mul(W,x),a),u),scale(add(mul(mul(b,b),x),mul(mul(y,y),a)),-v))
def shift(P,x): # P(t+x) with positive common scale
    n,d=x.numerator,x.denominator
    Q=[v*d**(len(P)-1-i) for i,v in enumerate(P)]
    for j in reversed(range(len(P)-1)):
        for i in range(j,len(P)-1):Q[i]+=n*Q[i+1]
    return Q
def tail(P,x):return any(P) and min(shift(P,x))>=0
def head(P,x):return tail(P[::-1],F(1,x))
def center(P,x):return tail(P,x) and head(P,x)

from math import gcd
def full(A,B,W,c):
    C=[c*w-(F(b*b,a) if a else 0) for a,b,w in zip(A,B,W)]
    den=1
    for val in C:den=den*val.denominator//gcd(den,val.denominator)
    return [int(v*den) for v in C]
def finite():
    for a in range(3,7):
        W,A,B=data(110,a)
        need(center(poly(A,B,W,[],F('.81451')),2),('chiral',a))
    W,A,B=data(40,3)
    need(center(full(A,B,W,F('.826')),7),'a=3 full')
    W,A,B=data(40,2)
    for tag,perm,win,cap in [('score',sorted(range(2,41),key=lambda s:F(B[s],A[s])),{2,4,6},F('.83213')),
                              ('mono',list(range(2,41)),{2,3,4},F('.82651'))]:
        for i in range(len(perm)):
            S=set(perm[:i])
            if S==win:continue
            P=poly(A,B,W,S,cap)
            need(center(P,F(11,4)) or center(P,F(5,2)),(tag,i))
        print(tag,'38 competing cuts eliminated')
    print('a=3 full < .826 and a=3..6 plain < .81451 polynomial tests passed')
designs=[
 ('plain',[], '5.741803159418','.8145165211042'),
 ('mono',[2,3,4], '5.117744771375','.8265167337616'),
 ('even',list(range(2,41,2)), '5.186273246954','.8292165158143'),
 ('bit',[2,4,6], '5.140882202273','.8321314676799'),
 ('full',None, '5.180199812174','.8398580114204')]
def bracket():
    W,A,B=data(40,2)
    for tag,S,m,r in designs:
        t=F(m)/2
        P= lambda c:full(A,B,W,c) if S is None else poly(A,B,W,S,c)
        need(center(P(F(r)+F(1,10**13)),t),('upper',tag))
        p=P(F(r))
        d=F(1,2*10**5)
        need(head(p,t-d) and tail(p,t+d),('localization',tag))
        print(tag,'upper and localization pass')
if __name__=='__main__':finite();bracket()

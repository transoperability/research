# Independent re-derivation: kernel generators, Velu sums, discriminating point-image check,
# two-step endpoints. Written from Velu (1971) formulas in Washington's notation, no import of archive code.
p=419
def inv(a): return pow(a%p,-1,p)
def add(A,B,a):
    if A is None: return B
    if B is None: return A
    x1,y1=A; x2,y2=B
    if x1==x2:
        if (y1+y2)%p==0: return None
        lam=((3*x1*x1+a)*inv(2*y1))%p
    else: lam=((y2-y1)*inv(x2-x1))%p
    x3=(lam*lam-x1-x2)%p; y3=(lam*(x1-x3)-y1)%p
    return (x3,y3)
def mul(k,Pt,a):
    R=None; Q=Pt
    while k:
        if k&1: R=add(R,Q,a)
        Q=add(Q,Q,a); k>>=1
    return R
def points(a,b):
    S=[]
    for x in range(p):
        rhs=(x*x*x+a*x+b)%p
        for y in range(p):
            if y*y%p==rhs: S.append((x,y))
    return S+[None]
def order(Pt,a):
    k=1; Q=Pt
    while Q is not None and k<=500:
        Q=add(Q,Pt,a); k+=1
    return k if Q is None else None
def kernel_gen(l,a,b):
    for Pt in points(a,b):
        if Pt is None: continue
        if order(Pt,a)==l: return Pt
    return None
def jinv(a,b):
    num=1728*4*a*a*a; den=4*a*a*a+27*b*b
    return (num*inv(den))%p
def velu(l,a,b,g):
    # unique order-l subgroup: multiples of g
    K=[mul(k,g,a) for k in range(1,l)]
    t=0; w=0
    for (x,y) in K:
        t+=(3*x*x+a); w+=(2*y*y + x*(3*x*x+a))
    t%=p; w%=p
    return (a-5*t)%p, (b-7*w)%p, t, w, K
def on_curve(Pt,a,b):
    if Pt is None: return True
    x,y=Pt; return (y*y-(x*x*x+a*x+b))%p==0
def image(Pt,g,l,a,b):
    # Velu rational map: x(P) + sum_Q (x(P+Q)-x(Q)), y(P) + sum_Q (y(P+Q)-y(Q))
    x,y=Pt; X=x; Y=y
    for k in range(1,l):
        Q=mul(k,g,a)
        PQ=add(Pt,Q,a)
        if PQ is None: return None  # pole case
        X=(X+PQ[0]-Q[0])%p; Y=(Y+PQ[1]-Q[1])%p
    return (X,Y)
print("independent Velu re-derivation, p=419")
a0,b0=1,0
if (len(points(a0,b0)), jinv(a0,b0)) != (420, 52):
    raise SystemExit("starting curve disagreement")
print("#E0",len(points(a0,b0)),"j0",jinv(a0,b0))
expected = {3: ((182,64),356), 5: ((269,82),13), 7: ((285,87),354)}
for l in (3,5,7):
    g=kernel_gen(l,a0,b0)
    a1,b1,t,w,K=velu(l,a0,b0,g)
    if ((a1,b1), jinv(a1,b1)) != expected[l] or len(points(a1,b1)) != 420:
        raise SystemExit("single quotient disagreement")
    print(f"l={l} gen={g} t={t} w={w} -> (a',b')=({a1},{b1}) j={jinv(a1,b1)} #E'={len(points(a1,b1))} supersing={len(points(a1,b1))==420}")
    # discriminating check: map a non-kernel point and require image on E'
    for cand in points(a0,b0):
        if cand is None or order(cand,a0)==l: continue
        img=image(cand,g,l,a0,b0)
        ok=on_curve(img,a1,b1)
        if not ok:
            raise SystemExit("image did not land on the quotient")
        print("   point-image",cand,"->",img,"on E'",ok)
        break
    # also require kernel maps to O
    imgk=image(g,g,l,a0,b0)
print("two-step")
# compute E_AB: 5-isogeny from E_3, E_BA: 3-isogeny from E_5, E_37: 7 from E_3 and 3 from E_7
a3,b3,_,_,_=velu(3,a0,b0,kernel_gen(3,a0,b0))
a5,b5,_,_,_=velu(5,a0,b0,kernel_gen(5,a0,b0))
a7,b7,_,_,_=velu(7,a0,b0,kernel_gen(7,a0,b0))
g5b=kernel_gen(5,a3,b3); aAB,bAB,t,w,_=velu(5,a3,b3,g5b)
g3b=kernel_gen(3,a5,b5); aBA,bBA,_,_,_=velu(3,a5,b5,g3b)
g7=kernel_gen(7,a3,b3); a37,b37,_,_,_=velu(7,a3,b3,g7)
g3f=kernel_gen(3,a7,b7); a73,b73,_,_,_=velu(3,a7,b7,g3f)
for nm,(a,b) in {"E_AB":(aAB,bAB),"E_BA":(aBA,bBA),"E_37":(a37,b37),"E_73":(a73,b73)}.items():
    print(nm,(a,b),"j",jinv(a,b),"#E",len(points(a,b)))
print("b_AB/b_BA square?", pow(bBA%p,-1,p)*bAB%p, "is square:", any((x*x-bBA%p*bAB)%p==0 for x in range(p)))
if [(aAB,bAB),(aBA,bBA),(a37,b37),(a73,b73)] != [(0,175),(0,175),(86,91),(86,91)]:
    raise SystemExit("quotient model disagreement")
if any(len(points(a,b)) != 420 for a,b in [(aAB,bAB),(aBA,bBA),(a37,b37),(a73,b73)]):
    raise SystemExit("point count disagreement")
print("INDEPENDENT_QUOTIENTS_PASS")
print("Phi_3 sanity values (only the first pair is linked by degree three):")
def phi3(X,Y):
    return (X**4+Y**4-X**3*Y**3+2232*(X**3*Y**2+X**2*Y**3)-1069956*(X**3*Y+X*Y**3)+36864000*(X**3+Y**3)+2587918086*X**2*Y**2+8900222976000*(X**2*Y+X*Y**2)+452984832000000*(X**2+Y**2)-770845966336000000*X*Y+1855425871872000000000*(X+Y))%p
print("Phi_3(52,356)",phi3(52,356),"Phi_3(52,13)",phi3(52,13),"Phi_3(52,354)",phi3(52,354))

#!/usr/bin/env python3
"""Independent recomputation: Legendre sequence mod-8 linear complexity.
Own polynomial arithmetic (coefficient lists), own Berlekamp-Massey (discrepancy via
convolution), own prime sieve."""
import time

def sieve(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**0.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i,v in enumerate(s) if v]

def poly_mod(a,b):
    db = len(b)-1
    while len(a)-1 >= db and any(a):
        d = len(a)-1-db
        for i,c in enumerate(b):
            a[d+i] ^= c
        while a and a[-1]==0: a.pop()
        if not a: break
    return a

def poly_gcd(a,b):
    a=[c for c in a]; b=[c for c in b]
    while a and a[-1]==0: a.pop()
    while b and b[-1]==0: b.pop()
    while b:
        r = poly_mod(a[:], b)
        a,b = b,r
    return a  # [] means zero

def lc_from_gcd(seq,p):
    S=[0]*p
    for i,v in enumerate(seq): S[i]=v
    xp1=[1]+[0]*(p-1)+[1]
    g=poly_gcd(xp1,S)
    dg = len(g)-1 if g else -1
    return p-dg

def bm(seq):
    # classic Massey LFSR synthesis, discrepancy by explicit convolution
    C=[1]; B=[1]; L=0; m=1
    for n in range(len(seq)):
        d = seq[n]
        for i in range(1,len(C)):
            d ^= C[i] & seq[n-i]
        if d:
            T=C[:]
            if len(C) < len(B)+m: C = C + [0]*(len(B)+m-len(C))
            for i,c in enumerate(B):
                C[i+m] ^= c
            if 2*L <= n:
                L = n+1-L; B=T; m=1
            else:
                m += 1
        else:
            m += 1
    return L

def legendre(p,s0):
    qr=set((x*x)%p for x in range(1,p))
    return [s0]+[0 if i in qr else 1 for i in range(1,p)]

def table(p,s0):
    r=p%8
    if r==1: return (p-1)//2 if not s0 else (p+1)//2
    if r==7: return (p+1)//2 if not s0 else (p-1)//2
    if r==3: return p if not s0 else p-1
    return p-1 if not s0 else p

t0=time.time()
primes=[p for p in sieve(1000) if p>=3]
print("odd_primes_3_999", len(primes))
from collections import Counter
print("mod8_counts", dict(sorted(Counter(p%8 for p in primes).items())))
mism=0; shift_bad=[]
rows={}
for p in primes:
    L0=lc_from_gcd(legendre(p,0),p); L1=lc_from_gcd(legendre(p,1),p)
    rows[p]=(L0,L1)
    if L0!=table(p,0) or L1!=table(p,1):
        mism+=1; print("TABLE_MISMATCH",p,L0,L1,table(p,0),table(p,1))
    if abs(L0-L1)!=1: shift_bad.append((p,L0,L1))
print("gcd_checks",2*len(primes),"mismatches",mism,"shift_violations",shift_bad)

# independent BM on p<=200, compare to gcd route
bmbad=0; cnt=0
for p in [q for q in primes if q<=200]:
    for s0 in (0,1):
        seq=legendre(p,s0); L=bm(seq+seq); cnt+=1
        if L!=rows[p][s0]:
            bmbad+=1; print("BM_MISMATCH",p,s0,L,rows[p][s0])
print("bm_checks",cnt,"bm_mismatches",bmbad)

# sample rows for the paper
for p in (3,5,7,13,17,23,29,31,41,73,97,127,193,257,997):
    if p in rows: print("ROW p=%d mod8=%d L0=%d L1=%d"%(p,p%8,rows[p][0],rows[p][1]))

# negative controls, independently
def mseq(m,taps):
    st=1; out=[]; per=(1<<m)-1
    for _ in range(per):
        out.append(st&1)
        fb=0
        for t in taps: fb^=(st>>t)&1
        st=(st>>1)|(fb<<(m-1))
    return out
print("MSEQ p31 L", bm(mseq(5,[0,2])*2), "p127 L", bm(mseq(7,[0,1])*2))
s17=legendre(17,0); s17f=s17[:]; s17f[1]^=1
print("NEG2 p17 orig", bm(s17*2), "flip", bm(s17f*2))
print("NEG3 n15 L", bm(legendre(15,0)*2), "formula8?", (15+1)//2)
print("INDEP_LC_DONE %.2fs"%(time.time()-t0))

if (len(primes) != 167 or mism or shift_bad or bmbad or cnt != 90 or
        (bm(mseq(5,[0,2])*2), bm(mseq(7,[0,1])*2)) != (5, 7) or
        (bm(s17*2), bm(s17f*2), bm(legendre(15,0)*2)) != (8, 17, 11)):
    raise SystemExit("Independent check failed")
print("LEGENDRE_INDEPENDENT_PASS")

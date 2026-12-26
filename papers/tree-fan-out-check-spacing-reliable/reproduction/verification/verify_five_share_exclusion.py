"""Exact verification of the five-share exclusion and the positive-share witness."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
import sys

def need(condition, message):
    if not condition: raise SystemExit(message)

def depth(k):
    d,p=0,1
    while p<1024: d+=1; p*=k
    return d

def base(k): return depth(k)*(1+F(k,20))

@lru_cache(None)
def z(D,k,rho):
    q=(1+9*F(7,9)**D)/100
    c=rho*q; r=(q-c)/(1-c)
    term=sum((-1)**(i-1)*comb(k,i)/(1-r**i) for i in range(1,k+1))
    return base(k)*term/(1-c)

def independent_z(D,k,rho):
    q=(1+9*F(7,9)**D)/100; c=rho*q; r=(q-c)/(1-c)
    e=[F(0)]
    for n in range(1,k+1):
        e.append((1+sum(comb(n,i)*r**i*(1-r)**(n-i)*e[i] for i in range(1,n)))/(1-r**n))
    return base(k)*e[k]/(1-c)

def checked_z(D,k,rho):
    a=z(D,k,rho)
    need(a==independent_z(D,k,rho),'recursion mismatch')
    return a

def witness(rho):
    minima={}
    for k in range(2,1025): minima.setdefault(depth(k),k)
    need(sorted(minima.values())==[2,3,4,6,11,32,1024],'depth set')
    need(min(map(base,minima.values()))==F(93,20),'base bound')
    s=F(1,20); win=z(3,6,rho)*(1+3*s)
    need(win<8 and F(93,20)*(1+21*s)>8,'pruning')
    lines=[(D,k) for k in minima.values() if base(k)<8 for D in range(21)]
    need(len(lines)==84,'line count')
    for D,k in lines:
        if (D,k)!=(3,6): need(z(D,k,rho)*(1+D*s)>win,'not unique')
    print(f'rho={rho}: unique (3,6), 84 exact comparisons')

def main():
    witness(F(0)); witness(F(1,10))
    rho=F(1,4); a,b,c=(checked_z(D,k,rho) for D,k in [(3,6),(4,11),(2,6)])
    need(4*b>3*a>2*c,'slope comparison')
    lo=(a-b)/(4*b-3*a); hi=(c-a)/(3*a-2*c)
    need(lo>F(49,1000)>hi,'separation')
    print('rho=1/4: incompatible bounds across 49/1000')
    for rho,lower in [(F(1,2),F(118,1000)),(F(3,4),F(318,1000)),(F(1),F(580,1000))]:
        need(checked_z(3,6,rho)-checked_z(3,11,rho)>lower,'strict dominance')
        print(f'rho={rho}: strict dominance for every s>=0')
    if '--negative-check' in sys.argv: raise SystemExit('positive-share witness contradicts continuous exclusion')
    print('FIVE_SHARE_EXCLUSION_PASS')
if __name__=='__main__': main()

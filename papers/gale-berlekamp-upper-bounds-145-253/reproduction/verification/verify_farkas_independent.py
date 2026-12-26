"""Rebuild the Hadamard parents and verify dual inequalities over integers."""

from collections import defaultdict
from itertools import combinations
from math import prod
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def propus():
    sets = (
        {0,2,3,5,10,11,12,16,21,25,26,27,32,34,35},
        {0,1,2,5,9,10,12,13,15,16,22,28,30,33,34,35},
        {0,2,4,6,10,11,12,13,16,19,20,22,30,31,33},
    )
    # Each block is (sign, circulant index, reverse rows, reverse columns).
    blocks = (
        ((-1,0,False,False),(1,1,False,True),(1,1,False,True),(1,2,False,True)),
        ((1,1,False,True),(1,2,True,False),(1,0,False,False),(-1,1,True,False)),
        ((1,1,False,True),(1,0,False,False),(-1,2,True,False),(1,1,True,False)),
        ((1,2,False,True),(-1,1,True,False),(1,1,True,False),(1,0,False,False)),
    )
    def element(i,j):
        row_block,row=divmod(i,37)
        col_block,col=divmod(j,37)
        sign,index,flip_row,flip_col=blocks[row_block][col_block]
        if flip_row:
            row=36-row
        if flip_col:
            col=36-col
        return sign*(-1 if (col-row)%37 in sets[index] else 1)
    raw=[[element(i,j) for j in range(148)] for i in range(148)]
    return [[h*row[0]*raw[0][j]*raw[0][0] for j,h in enumerate(row)] for row in raw]


def sylvester():
    return [[1-2*((i&j).bit_count()%2) for j in range(256)] for i in range(256)]


def orthogonal(H):
    bits = [sum(1<<i for i,x in enumerate(row) if x==-1) for row in H]
    return all((a^b).bit_count()==len(H)//2 for a,b in combinations(bits,2))


def check_case(H, filename):
    data=json.loads(Path(filename).read_text())
    m,n,c=data['m'],data['n'],(12 if data['m']==148 else data['c0'])
    R,D=data['R'],data['D']
    T,budget=data['T'],data['K']
    k=lambda score: ((m+c*c)*n-2*c*score-m)//8
    require(len(H)==m and n==m-len(R)==m-len(D) and k(T)==budget,filename)
    require(k(T+2*(budget//(c//2)+1))<0,('negative tail',filename))
    require(orthogonal(H) and all(prod(row)==1 for row in H), ('parent',m))
    HT=list(zip(*H))
    U = [prod(row[j] for j in D) for row in H]
    V = [prod(col[i] for i in R) for col in HT]
    e=abs(m-c*c)//4
    for sign,info in data['sigs'].items():
        sig=int(sign)
        cost_coef=defaultdict(int)
        select_coef=defaultdict(int)
        linear=defaultdict(int)
        rhs=0
        for move in info['duals']:
            typ,i,mult=move['kind'],move['idx'],move['mult']
            require(mult>=0,move)
            if typ.startswith('cost_'):
                cost_coef[typ[-1]]+=mult
                rhs+=mult*budget
            elif typ.startswith('oh_'):
                select_coef[typ[-1],i]+=mult
                rhs+=mult
            else:
                row_kind=typ.startswith('row')
                vec=H[i] if row_kind else HT[i]
                side=1 if typ.endswith('+') else -1
                other=V if row_kind else U
                own=U if row_kind else V
                deleted=R if row_kind else D
                first, second=('a','b') if row_kind else ('b','a')
                offset=sum(x*y for x,y in zip(vec,other))+c*sig*own[i]
                require(offset%4==0,move)
                rhs+=mult*((0 if i in deleted else e)-side*(offset//4))
                linear[second,i]+=mult*side*c*sig
                for j,value in enumerate(vec):
                    linear[first,j]+=mult*side*value
        terms=[]
        for name,entries in (('a',V),('b',U)):
            for j,polarity in enumerate(entries):
                for t in (-3,-2,-1,1,2,3):
                    cost=2*t*t+polarity*t
                    if cost<=budget:
                        terms.append(cost_coef[name]*cost+select_coef[name,j]+linear[name,j]*t)
        require(rhs==info['rhs_sum'] and rhs<0 and min(terms)==info['min_col']>=0, (n,sig,rhs,min(terms)))
        print(f'n={n} sign={sig:+} rhs={rhs} min={min(terms)}')


check_case(propus(),'witnesses/n145_farkas_1751.json')
check_case(sylvester(),'witnesses/n253_farkas_4037.json')
print('VERIFIED_DUALS_INDEPENDENT')

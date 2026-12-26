"""Standalone lower-DAG consumer. No producer, nauty, solver or peer imports."""
import copy
import itertools
import json
import math
import numpy as np
from functools import lru_cache
from pathlib import Path

HERE=Path(__file__).resolve().parent

def normalize(n,d,A,H):
    H=[h&A for h in H]
    while True:
        if not (all(H)): raise ValueError('empty positive pool')
        forced=0
        for h in H:
            if h.bit_count()==1:forced|=h
        if not forced:break
        d-=forced.bit_count();A&=~forced
        H=[h&A for h in H if not(h&forced)]
    if not (0<=d<=A.bit_count()): raise ValueError('assertion failed')
    H=sorted(set(H),key=lambda h:(h.bit_count(),h))
    minimal=[]
    for h in H:
        if not any(h&m==m for m in minimal):minimal.append(h)
    if not (d or not minimal): raise ValueError('assertion failed')
    return n,d,A,tuple(minimal)

@lru_cache(None)
def cardinality(state):
    # Item-by-item DP counts exact d-element choices and the pools they hit.
    n,d,A,H=state
    dp={(0,0):1}
    for i in range(n):
        if not(A>>i&1):continue
        signature=sum(1<<j for j,h in enumerate(H) if h>>i&1)
        nxt=dict(dp)
        for (chosen,hit),ways in dp.items():
            if chosen<d:
                key=chosen+1,hit|signature
                nxt[key]=nxt.get(key,0)+ways
        dp=nxt
    return dp.get((d,(1<<len(H))-1),0)

@lru_cache(None)
def exclusion_terms(H):
    terms={0:1}
    for h in H:
        previous=list(terms.items())
        for mask,c in previous:terms[mask|h]=terms.get(mask|h,0)-c
    return tuple((mask,c) for mask,c in terms.items() if c)

def questions(n,A,H):
    groups={}
    for i in range(n):
        if A>>i&1:
            signature=tuple(bool(h>>i&1) for h in H)
            groups.setdefault(signature,[]).append(i)
    prefixes=[[sum(1<<i for i in group[:a]) for a in range(len(group)+1)] for group in groups.values()]
    for masks in itertools.product(*prefixes):yield sum(masks)

def verify(doc,expected):
    if not (doc['format']=='SHALLOW_OR_LOWER_ISO_V2'): raise ValueError('assertion failed')
    records=doc['records'];states=[]
    for r in records:
        n,d,A,H=r['n'],r['d'],r['active'],tuple(r['positive'])
        if not (0<=A<(1<<n) and 0<=r['k']<=23 and r['horizon']>=0): raise ValueError('assertion failed')
        state=n,d,A,H
        if not (normalize(n,d,A,H)==state): raise ValueError('non-normalized record')
        if not (cardinality(state)==r['count'] and r['count']>1): raise ValueError('bad cardinality')
        states.append(state)
    if not (len(doc['roots'])==len(expected['cases'])): raise ValueError('assertion failed')
    for rid,line in zip(doc['roots'],expected['cases']):
        args=list(map(int,line.split()));n,d,A,k,depth,h=args[:6];H=args[6:]
        if not (len(H)==h): raise ValueError('assertion failed')
        if not (states[rid]==normalize(n,d,A,H)): raise ValueError('wrong root state')
        if not (records[rid]['k']==k and records[rid]['horizon']==depth): raise ValueError('wrong root budget')
    representatives=0;edges_checked=0
    for index,(r,state) in enumerate(zip(records,states)):
        n,d,A,H=state;k=r['k'];total=r['count']
        edges={edge[0]:edge for edge in r['edges']}
        if not (len(edges)==len(r['edges'])): raise ValueError('duplicate question')
        if total>2**k:
            if not (not edges): raise ValueError('assertion failed')
            continue
        if not (k>0 and r['horizon']>0): raise ValueError('unsupported terminal')
        required=set()
        terms=exclusion_terms(H)
        choose=[math.comb(a,d) if a>=d else 0 for a in range(n+1)]
        qs=np.fromiter(questions(n,A,H),dtype=np.uint32)
        representatives+=len(qs)
        magnitude=sum(abs(c) for mask,c in terms)*max(choose)
        if not (magnitude<=np.iinfo(np.int64).max): raise ValueError('int64 bound not certified')
        nc=np.zeros(len(qs),dtype=np.int64);ct=np.array(choose,dtype=np.int64)
        for mask,c in terms:
            bits=np.bitwise_count(np.uint32(A)&np.bitwise_not(qs|np.uint32(mask)))
            nc+=np.int64(c)*ct[bits]
        if not (np.all(nc>=0) and np.all(nc<=total)): raise ValueError('assertion failed')
        need=(nc>0)&(nc<total)&(np.maximum(nc,total-nc)<=2**(k-1))
        required=set(map(int,qs[need]))
        if not (set(edges)==required): raise ValueError('incomplete question cover')
        for q,answer,child,pi in edges.values():
            if not (answer in [0,1] and 0<=child<len(records)): raise ValueError('assertion failed')
            expected_child=normalize(n,d,A if answer else A&~q,H+(q,) if answer else H)
            if not (sorted(pi)==list(range(n))): raise ValueError('not a permutation')
            def img(mask):return sum(1<<pi[i] for i in range(n) if mask>>i&1)
            cn,cd,cA,cH=expected_child
            transported=normalize(cn,cd,img(cA),tuple(img(h) for h in cH))
            if not (states[child]==transported): raise ValueError('wrong transported response child')
            if not (records[child]['k']==k-1): raise ValueError('wrong child budget')
            edges_checked+=1
    reached=set();stack=list(doc['roots'])
    while stack:
        node=stack.pop()
        if node in reached:continue
        reached.add(node);stack.extend(e[2] for e in records[node]['edges'])
    if not (len(reached)==len(records)): raise ValueError('unreachable record')
    return dict(roots=len(doc['roots']),records=len(records),edges=edges_checked,
                regenerated_question_representatives=representatives,
                external_numeric_premises=0,full_record_DP_cardinality=True)

def main():
    doc=json.loads((HERE/'quotient_lower_dag_v01.json').read_text())
    expected=json.loads((HERE/'lower_roots_input_v01.json').read_text())
    result=verify(doc,expected)
    branch=next(i for i,r in enumerate(doc['records']) if r['edges'])
    leaf=next(i for i,r in enumerate(doc['records']) if not r['edges'])
    mutations=[]
    for name in ['missing_edge','bad_count','wrong_child_budget','wrong_response','wrong_root','wrong_permutation']:
        bad=copy.deepcopy(doc)
        if name=='missing_edge':bad['records'][branch]['edges'].pop()
        elif name=='bad_count':bad['records'][leaf]['count']+=1
        elif name=='wrong_child_budget':
            child=bad['records'][branch]['edges'][0][2];bad['records'][child]['k']+=1
        elif name=='wrong_response':bad['records'][branch]['edges'][0][1]^=1
        elif name=='wrong_permutation':bad['records'][branch]['edges'][0][3][0]=bad['records'][branch]['edges'][0][3][1]
        else:bad['roots'][0]=leaf
        try:verify(bad,expected)
        except (ValueError,IndexError):mutations.append(dict(name=name,rejected=True))
        else:raise RuntimeError('accepted mutation: '+name)
    out=dict(status='PASS',**result,mutations=mutations,
             method='separate implementation; DP node counts; exact split counts; regenerated query cover; explicit normalized child; decreasing budgets')
    print(json.dumps(out),flush=True)

if __name__=='__main__':main()

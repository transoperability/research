"""Extract actual external leaves and enumerate explicit lower-family embeddings."""
from pathlib import Path
from itertools import combinations
import json, hashlib

P=Path(__file__).resolve().parent
ROOT=P.parents[1]
BASE={(3,14):10,(4,15):12,(4,17):13,(5,17):15,(6,18):17,(6,20):18,
      (7,19):18,(7,20):19,(7,21):20}
cache={}
def family(n,d,H):
    key=n,d,tuple(H)
    if key not in cache:
        cache[key]=[sum(1<<i for i in c) for c in combinations(range(n),d)
                    if all(any(h>>i&1 for i in c) for h in H)]
    return cache[key]

def bits(x,n):return [i for i in range(n) if x>>i&1]
def witness(node):
    n,d,H,k=node['n'],node['d'],node['H'],node['k'];kind=node['kind'];dd,nn,b=node['source']
    if not (BASE[(dd,nn)]==b): raise ValueError('assertion failed')
    if kind=='M':
        if not (H==[] and d==dd and n>=nn and k<b): raise ValueError('assertion failed')
        return dict(method='unconstrained M subset; additional items normal',base=[dd,nn,b],enumerated_images=0)
    if kind in ('M_H1','M_FIX1_H1') and (dd,nn,b)==(6,20,18):
        fixed=None;remaining=H
        if kind=='M_FIX1_H1':
            if not (d==7 and n>=21): raise ValueError('assertion failed')
            for i in range(n):
                rem=[h for h in H if not h>>i&1]
                if len(rem)==1 and rem[0].bit_count()>=3:fixed=i;remaining=rem;break
            if not (fixed is not None): raise ValueError('assertion failed')
        else:
            if not (d==6 and n>=20): raise ValueError('assertion failed')
        if not (len(remaining)==1 and remaining[0].bit_count()>=3 and k<17): raise ValueError('assertion failed')
        tri=bits(remaining[0],n)[:3]
        order=tri+[i for i in range(n) if i not in tri and i!=fixed][:17]
        src=family(20,6,[7]);lower=17;method='certified S7 n20 d6 positive triple; optional fixed defective'
    elif kind=='M_H1':
        if not (d==5 and n>=17 and len(H)==1 and H[0].bit_count()>=3 and k<14 and (dd,nn,b)==(5,17,15)): raise ValueError('assertion failed')
        tri=bits(H[0],n)[:3];order=tri+[i for i in range(n) if i not in tri][:14]
        src=family(17,5,[7]);lower=14;method='one positive triple: first-test contradiction to M(5,17)>=15'
        fixed=None
    else:
        fixed=None;rem=H
        if kind=='M_FIX1_H2':
            if not (d==7 and n>=21): raise ValueError('assertion failed')
            for i in range(n):
                hh=[h for h in H if not h>>i&1]
                if len(hh)==2 and all(h.bit_count()>=3 for h in hh):
                    fixed=i;rem=hh;break
            if not (fixed is not None): raise ValueError('assertion failed')
        else:
            if not (kind in ['M_H2','M_H2_DISJ'] and d==6 and n>=20): raise ValueError('assertion failed')
        if not ((dd,nn,b)==(6,20,18) and len(rem)==2 and k<16): raise ValueError('assertion failed')
        A,B=min(((sum(1<<i for i in ca),sum(1<<i for i in cb))
                 for ca in combinations(bits(rem[0],n),3) for cb in combinations(bits(rem[1],n),3)),
                key=lambda ab:((ab[0]&ab[1]).bit_count(),ab))
        overlap=(A&B).bit_count();excluded=set(() if fixed is None else [fixed])
        if overlap==0:
            head=bits(A,n)+bits(B,n)
            order=head+[i for i in range(n) if i not in excluded and i not in head][:14]
            src=family(20,6,[7,56]);lower=16;method='certified U7 n20 d6 H[7,56]'
        elif overlap==1:
            head=bits(A&B,n)+bits(A&~B,n)+bits(B&~A,n)
            order=head+[i for i in range(n) if i not in excluded and i not in head][:15]
            src=family(20,6,[7,25]);lower=16;method='certified V7 n20 d6 H[7,25]'
        elif overlap==2:
            head=bits(A&B,n);tails=set(bits(A^B,n))
            order=head+[i for i in range(n) if i not in excluded|tails and i not in head][:16]
            src=family(18,6,[3]);lower=16;method='two tails normal; Leu2.8 plus M(5,17)>=15'
        else:
            head=bits(A,n)
            order=head+[i for i in range(n) if i not in excluded and i not in head][:17]
            src=family(20,6,[7]);lower=17;method='one positive triple: first-test contradiction to M(6,20)>=18'
        if not (lower>k): raise ValueError('assertion failed')
    if not (len(order)==len(set(order)) and (fixed is None or fixed not in order)): raise ValueError('assertion failed')
    if not (len(order) in [17,18,20]): raise ValueError('assertion failed')
    images=set()
    for s in src:
        target=sum(1<<order[i] for i in range(len(order)) if s>>i&1)
        if fixed is not None:target|=1<<fixed
        if not (target.bit_count()==d and all(target&h for h in H)): raise ValueError('assertion failed')
        images.add(target)
    if not (len(images)==len(src)): raise ValueError('assertion failed')
    return dict(method=method,lower=lower,fixed_defective=fixed,mapping=order,enumerated_images=len(images))

def main():
    consumed=json.loads((P/'CONSUMPTION_v03.json').read_text())
    if consumed['status']!='PASS': raise ValueError('consumption record is not PASS')
    absent=[Path(r['file']).name for r in consumed['results'] if not (ROOT/r['file']).is_file()]
    if absent:
        print('NOT RUN: this audit reads the external certificate streams, which are not in this archive.')
        print('Download them from https://doi.org/10.5281/zenodo.24582508 and place them under',"the folder 'streams' as listed in CONSUMPTION_v03.json, next to this package's folder.")
        print('Missing:',', '.join(absent))
        return
    output=[];unique={}
    for record in consumed['results']:
        f=ROOT/record['file'];digest=hashlib.sha256();leaves=[];count=0
        with f.open('rb') as stream:
            for line_number,line in enumerate(stream,1):
                digest.update(line)
                if b'"kind"' not in line:continue
                count+=1
                if b'"kind":"auto"' in line or b'"kind":"count"' in line:continue
                node=json.loads(line.rstrip().rstrip(b','))
                key=json.dumps(node,sort_keys=True)
                if key not in unique:unique[key]=witness(node)
                leaves.append(dict(line=line_number,node=node,witness=unique[key]))
        if not (digest.hexdigest()==record['sha256']): raise ValueError('source changed since full consumer')
        output.append(dict(file=record['file'],sha256=digest.hexdigest(),all_records=count,external_leaves=leaves))
        print(f.name,'leaves',len(leaves),'records',count,flush=True)
    result=dict(status='PASS',scope='actual external leaves independently bound to existing lower families; base large certificates reused',
                results=output,unique_leaf_states=len(unique),total_images=sum(v['enumerated_images'] for v in unique.values()))
    print(json.dumps({k:v for k,v in result.items() if k!='results'},indent=2));print('ALL EXTERNAL LEAVES PASS',flush=True)
if __name__=='__main__':main()

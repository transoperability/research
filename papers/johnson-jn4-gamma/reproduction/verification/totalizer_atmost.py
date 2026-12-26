"""Johnson J(n,4) 지배집합 <= K : totalizer(단항 합) 인코딩. Sinz 순차 카운터 대체판.
사용: totalizer_atmost.py n K out.cnf
변수 1..|V| = 정점 x_v, 이후 totalizer 보조변수.
"""
import sys, itertools

class Enc:
    def __init__(self): self.nv=0; self.cl=[]
    def new(self):
        self.nv+=1; return self.nv
    def add(self,*lits):
        self.cl.append(tuple(lits))

def totalizer(e, lits):
    """lits: 입출력 리터럴 리스트 -> 단항 부분합 o[1..len] 반환, o[i]= 'i개 이상 참'"""
    if len(lits)==1:
        return [lits[0]]
    mid=len(lits)//2
    L=totalizer(e,lits[:mid]); R=totalizer(e,lits[mid:])
    o=[e.new() for _ in range(len(L)+len(R))]
    for i,a in enumerate(L):           # a_i(>=i+1) -> o_i(>=i+1)
        e.add(-a, o[i])
    for j,b in enumerate(R):           # b_j(>=j+1) -> o_j(>=j+1)
        e.add(-b, o[j])
    for i,a in enumerate(L):
        for j,b in enumerate(R):        # a_i(>=i+1) & b_j(>=j+1) -> o_{i+j+1}(>=i+j+2)
            if i+j+1 < len(o): e.add(-a,-b,o[i+j+1])
    for i,a in enumerate(L):          # 하향: o_{i+j+1}(>=i+j+2) -> A_{i}(>=i+1) | B_{j}(>=j+1)
        for j,b in enumerate(R):
            if i+j+1 < len(o): e.add(-o[i+j+1], a, b)
    return o

def build(n,K):
    V=[frozenset(c) for c in itertools.combinations(range(n),4)]; idx={v:i for i,v in enumerate(V)}
    e=Enc()
    e.nv=len(V)                      # x_v = 1..|V|
    xs=list(range(1,len(V)+1))
    o=totalizer(e,xs)                # o[i] = i개 이상 참
    # <=K  : o[K] (K+1개 이상) 금지
    e.add(-o[K])
    # 덮개 조건: 모든 4-집합 T 에 대해 OR_{F: |F∩T|>=3} x_F
    for T in V:
        cov=[idx[frozenset(T-{a}|{b})] for a in T for b in range(n) if b not in T]+[idx[T]]
        e.add(*[xs[i] for i in sorted(set(cov))])
    return e,V

def write(e,path):
    with open(path,'w') as f:
        f.write("p cnf %d %d\n"%(e.nv,len(e.cl)))
        for c in e.cl: f.write(" ".join(map(str,c))+" 0\n")

def dpll(cl,nv):
    from collections import defaultdict
    def solve(assign):
        # 단순 단위 전파 + 첫 미할당 변수 분기 (작은 인스턴스 전용)
        while True:
            units=[]
            for c in cl:
                sat=False; un=[]
                for l in c:
                    v=abs(l)
                    if v in assign:
                        if assign[v]==(l>0): sat=True;break
                    else: un.append(l)
                if sat: continue
                if not un: return None
                if len(un)==1: units.append(un[0])
            if not units: break
            for u in units:
                v=abs(u)
                if v in assign and assign[v]!=(u>0): return None
                assign[v]=(u>0)
        v=None
        for i in range(1,nv+1):
            if i not in assign: v=i;break
        if v is None: return assign
        for val in (True,False):
            a2=dict(assign); a2[v]=val
            r=solve(a2)
            if r is not None: return r
        return None
    return solve({})

if __name__=="__main__":
    n=int(sys.argv[1]);K=int(sys.argv[2]);out=sys.argv[3]
    e,V=build(n,K); write(e,out)
    print(f"n={n} K={K} vars={e.nv} clauses={len(e.cl)} -> {out}")
    if n<=6:
        m=dpll(e.cl,e.nv)
        print("DPLL:", "SAT" if m else "UNSAT",
              "chosen="+str([V[i] for i in range(len(V)) if m.get(i+1)]) if m else "")

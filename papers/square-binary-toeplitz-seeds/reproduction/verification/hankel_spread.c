// Square binary Toeplitz minimal seed spaces: all (d-1)-dim W in F2[z]_{<2d-1} avoiding nonzero products D*Q (deg<d).
// Independent implementation: C, bitset of products, DFS on echelon basis w_k = z^{d+k} + low_k, membership by echelon reduction.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int d; static uint8_t *forb; static u64 basis[32]; static u64 *span; static long nfound=0, nonrec=0, nodes=0;
static u64 irrset_hit[1<<14];
static u64 mul(u64 a,u64 b){u64 p=0;while(b){if(b&1)p^=a;a<<=1;b>>=1;}return p;}
static int deg(u64 a){return a?63-__builtin_clzll(a):-1;}
static u64 rem_(u64 a,u64 m){int dm=deg(m);while(deg(a)>=dm)a^=m<<(deg(a)-dm);return a;}
static int irreducible(u64 f){int n=deg(f);for(u64 g=2;deg(g)<=n/2;g++)if(rem_(f,g)==0)return 0;return 1;}
static int inW(u64 p,int k){for(int j=k-1;j>=0;j--)if(p>>(d+j)&1)p^=basis[j];return p==0;}
static void dfs(int k){
  nodes++;
  long sz=1L<<k;
  if(k==d-1){ nfound++; u64 f=basis[0];
    int rec=1; for(int j=0;j<d-1;j++) if(!inW(f<<j,k)) rec=0;
    if(!rec){ nonrec++; if(nonrec<=5){printf("NONREC d=%d:",d);for(int j=0;j<k;j++)printf(" %llx",(unsigned long long)basis[j]);printf("\n");} }
    else irrset_hit[f-(1ULL<<d)]++;
    return; }
  u64 lead=1ULL<<(d+k);
  for(u64 low=0;low<(1ULL<<d);low++){ u64 c=lead^low; long i;
    for(i=0;i<sz;i++){u64 v=span[i]^c; if(forb[v>>3]>>(v&7)&1)break;}
    if(i<sz)continue;
    for(i=0;i<sz;i++)span[sz+i]=span[i]^c;
    basis[k]=c; dfs(k+1);
  }
}
int main(int argc,char**argv){ d=atoi(argv[1]); int L=2*d-1;
  forb=calloc((1UL<<L)/8+1,1); span=malloc(sizeof(u64)<<d);
  for(u64 a=1;a<(1ULL<<d);a++)for(u64 b=a;b<(1ULL<<d);b++){u64 p=mul(a,b);forb[p>>3]|=1<<(p&7);}
  span[0]=0; dfs(0);
  long nirr=0, match=1; for(u64 f=1ULL<<d;f<(2ULL<<d);f++){int ir=irreducible(f); nirr+=ir; if((ir?1:0)!=(irrset_hit[f-(1ULL<<d)]==1)) match=0;}
  printf("d=%d found=%ld nonrec=%ld irreducibles=%ld gen_set_equals_irreducibles=%s nodes=%ld\n",d,nfound,nonrec,nirr,match?"YES":"NO",nodes);
  return 0; }

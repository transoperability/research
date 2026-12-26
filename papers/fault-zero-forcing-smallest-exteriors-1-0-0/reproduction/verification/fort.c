// Independent check (no forcing DP): minimal forts by ascending masks; seed B is k-robust iff |B∩F|>=t for every minimal fort F.
// usage: ./fort t r q Z wit edges...   checks: wit hits all forts >=t, and NO seed of size Z-1 does (so Z exact).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int N,t; uint32_t adj[32]; uint32_t *forts; int nf=0;
int ok(uint32_t B){for(int j=0;j<nf;j++) if(__builtin_popcount(B&forts[j])<t) return 0; return 1;}
int main(int argc,char**argv){t=atoi(argv[1]);int r=atoi(argv[2]),q=atoi(argv[3]),Z=atoi(argv[4]);uint32_t wit=strtoul(argv[5],0,10);N=q+r;
  for(int a=6;a<argc;a++){int u,v;sscanf(argv[a],"%d-%d",&u,&v);adj[u]|=1u<<v;adj[v]|=1u<<u;}
  int prev=0;for(int i=0;i<r;i++){int x=q+i;adj[prev]|=1u<<x;adj[x]|=1u<<prev;prev=x;}adj[prev]|=1u<<1;adj[1]|=1u<<prev;
  uint32_t full=(1u<<N)-1; uint8_t*has=calloc((size_t)full+1,1); forts=malloc(4u<<16); int minf=99;
  for(uint32_t b=1;b<=full;b++){int h=0; for(int i=0;i<N&&!h;i++) if(b>>i&1 && has[b^(1u<<i)]) h=1;
    if(!h){int fort=1; for(int i=0;i<N&&fort;i++) if(!(b>>i&1) && __builtin_popcount(adj[i]&b)==1) fort=0;
      if(fort){h=1;forts[nf++]=b; int p=__builtin_popcount(b); if(p<minf)minf=p;}}
    has[b]=h; if(b==full)break;}
  int wok=(__builtin_popcount(wit)==Z)&&ok(wit); long cnt=0,bad=0;
  // all subsets of size Z-1 (Gosper)
  uint32_t s=(1u<<(Z-1))-1; while(s<=full){cnt++; if(ok(s)){bad++;break;} uint32_t c=s&-s, rr=s+c; s=(((rr^s)>>2)/c)|rr; if(rr==0||rr>full+0u&&0)break; if(s>full)break;}
  printf("t=%d q=%d r=%d N=%d minimal_forts=%d min_fort=%d witness_ok=%d size_%d_checked=%ld feasible_found=%ld -> %s\n",t,q,r,N,nf,minf,wok,Z-1,cnt,bad,(wok&&!bad)?"Z EXACT":"MISMATCH");}

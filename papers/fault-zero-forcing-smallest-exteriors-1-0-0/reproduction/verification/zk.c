// Robust zero forcing number Z_k for one graph: ./zk t r u-v-edges... ; exterior vertices 0..q-1, path 0 - q..q+r-1 - 1.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){int t=atoi(argv[1]),r=atoi(argv[2]),q=atoi(argv[3]);int N=q+r;uint32_t adj[32]={0};
  for(int a=4;a<argc;a++){int u,v;sscanf(argv[a],"%d-%d",&u,&v);adj[u]|=1u<<v;adj[v]|=1u<<u;}
  int prev=0;for(int i=0;i<r;i++){int x=q+i;adj[prev]|=1u<<x;adj[x]|=1u<<prev;prev=x;}adj[prev]|=1u<<1;adj[1]|=1u<<prev;
  uint32_t full=(N==32)?0xffffffffu:((1u<<N)-1); uint8_t *z=malloc((size_t)full+1), *d=malloc((size_t)full+1);
  for(int64_t b=full;b>=0;b--){ if(b==full){z[b]=1;continue;} int forced=0;
    for(int i=0;i<N&&!forced;i++) if(b>>i&1){uint32_t w=adj[i]&~(uint32_t)b; if(w&&!(w&(w-1))){z[b]=z[b|w];forced=1;}}
    if(!forced) z[b]=0; }
  int best=99; uint32_t wit=0;
  for(uint64_t b=1;b<=full;b++){ if(!z[b]){d[b]=0;continue;} int m=99; for(int i=0;i<N;i++) if(b>>i&1){int x=d[b^(1u<<i)]; if(x<m)m=x;} d[b]=1+m;
    if(d[b]>=t){int pc=__builtin_popcount(b); if(pc<best){best=pc;wit=b;}} }
  printf("t=%d q=%d r=%d N=%d Z=%d wit=%u\n",t,q,r,N,best,wit); return 0;}

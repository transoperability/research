// v2: same enumeration as hankel_spread.c, plus (a) static per-level list of lows whose candidate itself is a non-product,
// (b) split of level-0 branches (generator f) across workers: ./hankel_spread2 d wid nw. Prints one line per found W: "W f nonrec".
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int d; static uint8_t *forb; static u64 basis[32]; static u64 *span; static u64 *lows[32]; static long nl[32]; static long nodes=0;
static u64 mul(u64 a,u64 b){u64 p=0;while(b){if(b&1)p^=a;a<<=1;b>>=1;}return p;}
static inline int isf(u64 v){return forb[v>>3]>>(v&7)&1;}
static int inW(u64 p,int k){for(int j=k-1;j>=0;j--)if(p>>(d+j)&1)p^=basis[j];return p==0;}
static void dfs(int k,int wid,int nw){
  nodes++; long sz=1L<<k;
  if(k==d-1){u64 f=basis[0];int rec=1;for(int j=0;j<d-1;j++)if(!inW(f<<j,k))rec=0;
    printf("W %llx %d\n",(unsigned long long)f,!rec);return;}
  u64 lead=1ULL<<(d+k);
  for(long t=0;t<nl[k];t++){ if(k==0 && (t%nw)!=wid) continue;
    u64 c=lead^lows[k][t]; long i;
    for(i=1;i<sz;i++) if(isf(span[i]^c)) break;
    if(i<sz) continue;
    for(i=0;i<sz;i++) span[sz+i]=span[i]^c;
    basis[k]=c; dfs(k+1,wid,nw);}
}
int main(int argc,char**argv){d=atoi(argv[1]);int wid=atoi(argv[2]),nw=atoi(argv[3]);int L=2*d-1;
  forb=calloc((1UL<<L)/8+1,1); span=malloc(sizeof(u64)<<d);
  for(u64 a=1;a<(1ULL<<d);a++)for(u64 b=a;b<(1ULL<<d);b++){u64 p=mul(a,b);forb[p>>3]|=1<<(p&7);}
  for(int k=0;k<d-1;k++){lows[k]=malloc(sizeof(u64)<<d);nl[k]=0;u64 lead=1ULL<<(d+k);
    for(u64 lo=0;lo<(1ULL<<d);lo++) if(!isf(lead^lo)) lows[k][nl[k]++]=lo;}
  span[0]=0; dfs(0,wid,nw); fprintf(stderr,"wid=%d nodes=%ld\n",wid,nodes); return 0;}

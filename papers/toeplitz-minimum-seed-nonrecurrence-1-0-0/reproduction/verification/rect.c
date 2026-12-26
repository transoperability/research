// Rectangular binary Toeplitz minimum seed spaces: all (h-1)-dim W in F2[z]_{<n+m-1} avoiding nonzero D*Q, deg D<n, deg Q<m.
// Echelon basis w_k = z^{d0+k} + low (deg low < d0). Prints "W f nonrec" per space.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int n,m,d0,h; static uint8_t *forb; static u64 basis[32],*span,*lows[32]; static long nl[32];
static u64 mul(u64 a,u64 b){u64 p=0;while(b){if(b&1)p^=a;a<<=1;b>>=1;}return p;}
static inline int isf(u64 v){return forb[v>>3]>>(v&7)&1;}
static int inW(u64 p,int k){for(int j=k-1;j>=0;j--)if(p>>(d0+j)&1)p^=basis[j];return p==0;}
static void dfs(int k){ long sz=1L<<k;
  if(k==h-1){u64 f=k?basis[0]:0;int rec=1;
    if(k){for(int j=0;j<h-1;j++)if(!inW(f<<j,k))rec=0;}
    printf("W %llx %d\n",(unsigned long long)f,!rec);return;}
  u64 lead=1ULL<<(d0+k);
  for(long t=0;t<nl[k];t++){u64 c=lead^lows[k][t];long i;
    for(i=1;i<sz;i++)if(isf(span[i]^c))break; if(i<sz)continue;
    for(i=0;i<sz;i++)span[sz+i]=span[i]^c; basis[k]=c; dfs(k+1);}}
int main(int argc,char**argv){n=atoi(argv[1]);m=atoi(argv[2]);d0=n>m?n:m;h=n<m?n:m;int L=n+m-1;
  forb=calloc((1UL<<L)/8+1,1);span=malloc(sizeof(u64)<<h);
  for(u64 a=1;a<(1ULL<<n);a++)for(u64 b=1;b<(1ULL<<m);b++){u64 p=mul(a,b);forb[p>>3]|=1<<(p&7);}
  for(int k=0;k<h-1;k++){lows[k]=malloc(sizeof(u64)<<d0);nl[k]=0;u64 lead=1ULL<<(d0+k);
    for(u64 lo=0;lo<(1ULL<<d0);lo++)if(!isf(lead^lo))lows[k][nl[k]++]=lo;}
  span[0]=0;dfs(0);return 0;}

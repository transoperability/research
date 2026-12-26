/* Independent exhaustive check (no symmetry reduction beyond fixing one row):
   maximum number of rows of an H_p-equivariant CFA of order p^2 (Lemma 4.2 of
   Wu-Wang-Zha, arXiv:2612.41127v1), for p = 3 or 5.  Orbits by brute force.
   Usage: ./independent_maxclique p   (memory only; no file I/O). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int p,p2,m; static int orb[64]; static int H[16];
static int rows[40000][8]; static int nr=0;
static uint64_t *adj; static int W;
static int r0[8];
static int validdiff(const int*a,const int*b){int seen=0;for(int j=0;j<m;j++){int d=((a[j]-b[j])%p2+p2)%p2;if(!d)return 0;int o=orb[d];if(seen>>o&1)return 0;seen|=1<<o;}return 1;}
static int cur[8];
static void gen(int col,int used){ if(col==m){ if(validdiff(cur,r0)){memcpy(rows[nr++],cur,sizeof cur);} return;}
 for(int v=1;v<p2;v++){int o=orb[v]; if(used>>o&1)continue; cur[col]=v; gen(col+1,used|1<<o);} }
static int best=0; static long long cnt[10];
static void expand(uint64_t*P,int size){ cnt[size]++; if(size>best)best=size;
 for(int w=0;w<W;w++){ while(P[w]){ int b=__builtin_ctzll(P[w]); int v=w*64+b; P[w]&=P[w]-1;
   uint64_t *N=malloc(8*W); int any=0; for(int x=0;x<W;x++){N[x]=P[x]&adj[(size_t)v*W+x]; any|=N[x]!=0;}
   expand(N,size+1); free(N);} } }
int main(int argc,char**argv){ p=atoi(argv[1]); p2=p*p; m=p+1;
 int k=0; for(int u=1;u<p2;u++) if(u%p){ int x=1; for(int e=0;e<p;e++)x=x*u%p2; int f=0; for(int i=0;i<k;i++) if(H[i]==x)f=1; if(!f)H[k++]=x;}
 if(k!=p-1){printf("H size %d\n",k);return 1;}
 int rep[64]; int no=0; for(int x=1;x<p2;x++){int mn=p2; for(int i=0;i<k;i++){int y=H[i]*x%p2; if(y<mn)mn=y;} int id=-1; for(int i=0;i<no;i++) if(rep[i]==mn) id=i; if(id<0){rep[no]=mn;id=no++;} orb[x]=id;}
 printf("p=%d orbits=%d reps:",p,no); for(int i=0;i<no;i++)printf(" %d",rep[i]); printf("\n");
 for(int j=0;j<m;j++) r0[j]=rep[j];
 gen(0,0); printf("rows compatible with row0 = %d\n",nr);
 W=(nr+63)/64; adj=calloc((size_t)nr*W,8); long long e=0;
 for(int i=0;i<nr;i++) for(int j=i+1;j<nr;j++) if(validdiff(rows[i],rows[j])){adj[(size_t)i*W+j/64]|=1ULL<<(j%64); e++;}
 printf("edges(i<j)=%lld\n",e);
 /* forward-only adjacency => each clique enumerated once */
 uint64_t*P=calloc(W,8); for(int i=0;i<nr;i++)P[i/64]|=1ULL<<(i%64);
 expand(P,0);
 printf("max clique in compat graph=%d => max equivariant rows=%d\n",best,best+1);
 for(int s=1;s<=best;s++) printf("cliques of size %d: %lld\n",s,cnt[s]);
 return 0; }

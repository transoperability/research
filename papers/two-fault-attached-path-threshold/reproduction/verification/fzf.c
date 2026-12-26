// Exact enumeration of fault-tolerant zero forcing on attached-path graphs.
// Graph = exterior Q on n labeled vertices (u=0,v=1; edge bits over pairs i<j in lexicographic order,
// as in the companion replay) + path u,w1..wr,v. Z_t = min |B| with every (t-1)-loss still forcing.
// usage: fzf n t r1 r2 [single_e]   -> compares Z(G_r1) vs Z(G_r2) over canonical exterior graphs.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N; static unsigned A[32]; static unsigned char dist[1<<14];
static int forces(unsigned b){ unsigned full=(1u<<N)-1;
  for(;;){ unsigned old=b; for(int i=0;i<N;i++) if(b>>i&1){ unsigned w=A[i]&~b; if(w && !(w&(w-1))) b|=w; }
    if(b==old) return b==full; } }
static int Z(int t, unsigned *wit){ unsigned full=(1u<<N)-1; int best=999; *wit=0; dist[0]=0;
  for(unsigned b=1;b<=full;b++){ if(!forces(b)){dist[b]=0;continue;}
    int m=255; for(int i=0;i<N;i++) if(b>>i&1){ int d=dist[b^(1u<<i)]; if(d<m)m=d; }
    dist[b]=m+1; if(dist[b]>=t){ int c=__builtin_popcount(b); if(c<best){best=c;*wit=b;} } }
  return best; }
static int P[64][2],np;
static void build(int n,unsigned e,int r){ N=n+r; memset(A,0,sizeof A);
  for(int k=0;k<np;k++) if(e>>k&1){int i=P[k][0],j=P[k][1]; A[i]|=1u<<j; A[j]|=1u<<i;}
  int p[40],L=0; p[L++]=0; for(int i=0;i<r;i++) p[L++]=n+i; p[L++]=1;
  for(int i=0;i+1<L;i++){ A[p[i]]|=1u<<p[i+1]; A[p[i+1]]|=1u<<p[i]; } }
static int perms[5040*2][8], nperm;
static void genperm(int n){ int rest[8],m=n-2; for(int i=0;i<m;i++) rest[i]=i+2; nperm=0;
  int c[8]={0}; int a[8]; for(int i=0;i<m;i++)a[i]=rest[i];
  // Heap's algorithm
  for(int sw=0;sw<2;sw++){ for(int i=0;i<m;i++){a[i]=rest[i];c[i]=0;}
    #define EMIT { int*q=perms[nperm++]; q[0]=sw?1:0; q[1]=sw?0:1; for(int i=0;i<m;i++) q[i+2]=a[i]; }
    EMIT; int i=0; while(i<m){ if(c[i]<i){ int j=(i%2==0)?0:c[i]; int tmp=a[j];a[j]=a[i];a[i]=tmp; EMIT; c[i]++; i=0;} else {c[i]=0;i++;} } }
  }
static int pidx[8][8];
static unsigned canon(int n,unsigned e){ unsigned best=e;
  for(int p=0;p<nperm;p++){ unsigned f=0; for(int k=0;k<np;k++) if(e>>k&1){ int i=perms[p][P[k][0]], j=perms[p][P[k][1]]; f|=1u<<pidx[i][j]; } if(f<best)best=f; }
  return best; }
int main(int argc,char**argv){
  if(argc==1){
    int n=7,t=3,r1=4,r2=5; unsigned e=44148u,W1,W2;
    np=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){P[np][0]=i;P[np][1]=j;pidx[i][j]=pidx[j][i]=np;np++;}
    genperm(n); build(n,e,r1); int a=Z(t,&W1); build(n,e,r2); int b=Z(t,&W2);
    printf("e=%u Z(r=%d)=%d wit=%u  Z(r=%d)=%d wit=%u\n",e,r1,a,W1,r2,b,W2); return 0;
  }
  if(argc!=5 && argc!=6){fprintf(stderr,"Usage: fzf n t r1 r2 [exterior]\n");return 2;}
  int n=atoi(argv[1]),t=atoi(argv[2]),r1=atoi(argv[3]),r2=atoi(argv[4]);
  if(n<2 || n>7 || t<1 || t>14 || r1<1 || r2<1 || r1>14-n || r2>14-n){
    fprintf(stderr,"Out-of-range graph or loss parameter\n");return 2;
  }
  np=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){P[np][0]=i;P[np][1]=j;pidx[i][j]=pidx[j][i]=np;np++;}
  genperm(n); unsigned W1,W2;
  if(argc>5){ unsigned e=atoi(argv[5]);
    if(e>=(1u<<np)){fprintf(stderr,"Out-of-range exterior encoding\n");return 2;}
    build(n,e,r1); int a=Z(t,&W1); build(n,e,r2); int b=Z(t,&W2);
    printf("e=%u Z(r=%d)=%d wit=%u  Z(r=%d)=%d wit=%u\n",e,r1,a,W1,r2,b,W2); return 0; }
  long reps=0,diff=0;
  for(unsigned e=0;e<(1u<<np);e++){ if(canon(n,e)!=e) continue; reps++;
    build(n,e,r1); int a=Z(t,&W1); build(n,e,r2); int b=Z(t,&W2);
    if(a!=b){ diff++; printf("DIFF e=%u Z(r=%d)=%d (wit %u)  Z(r=%d)=%d (wit %u)\n",e,r1,a,W1,r2,b,W2); } }
  printf("n=%d t=%d r=%d vs %d: canonical exteriors %ld, differences %ld\n",n,t,r1,r2,reps,diff); return 0; }

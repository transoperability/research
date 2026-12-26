// a(n) = # symmetric Boolean f on n vars with first-order correlation immunity (Walsh at weight-1 points = 0).
// f <-> weight vector b_0..b_n; condition sum b_i c_i = 0, c_i = C(n-1,i)-C(n-1,i-1); c_{n-i} = -c_i.
// Pair (i,n-i): contributes d*c_i, d in {-1,0,0,+1}. a(n) = (n even ? 2 : 1) * sum_{d} 2^{#zeros} [sum d_i c_i = 0]. MITM.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef struct {int64_t s; uint64_t w;} E;
static int cmp(const void*a,const void*b){int64_t x=((E*)a)->s,y=((E*)b)->s; return (x>y)-(x<y);}
static int64_t C[70][70];
static size_t gen(int64_t*c,int k,E*out){size_t m=1; out[0].s=0; out[0].w=1;
  for(int j=0;j<k;j++){size_t mm=m; for(size_t t=0;t<mm;t++){E e=out[t]; out[t].w=2*e.w; out[m].s=e.s+c[j]; out[m].w=e.w; m++; out[m].s=e.s-c[j]; out[m].w=e.w; m++;}} return m;}
int main(int argc,char**argv){
  if (argc != 3) { fprintf(stderr, "Usage: symci first_n last_n\n"); return 2; }
  int n0=atoi(argv[1]), n1=atoi(argv[2]);
  if (n0<1 || n0>n1 || n1>60) { fprintf(stderr, "Require 1 <= first_n <= last_n <= 60\n"); return 2; }
  for(int i=0;i<n1;i++){C[i][0]=1; for(int j=1;j<=i;j++) C[i][j]=C[i-1][j-1]+(j<i?C[i-1][j]:0);}
  for(int n=n0;n<=n1;n++){int64_t c[40]; int P=0; for(int i=0;2*i<n;i++){ c[P++]=C[n-1][i]-(i?C[n-1][i-1]:0);} // i < n-i
    int ka=P/2, kb=P-ka; size_t sa=1,sb=1; for(int j=0;j<ka;j++)sa*=3; for(int j=0;j<kb;j++)sb*=3;
    E*A=malloc(sa*sizeof(E)),*B=malloc(sb*sizeof(E));
    if (!A || !B) { free(A); free(B); fprintf(stderr, "Allocation failed\n"); return 2; }
    gen(c,ka,A); gen(c+ka,kb,B);
    qsort(A,sa,sizeof(E),cmp); qsort(B,sb,sizeof(E),cmp);
    // merge A ascending with -B (B descending)
    unsigned __int128 tot=0; size_t i=0; long j=(long)sb-1;
    while(i<sa && j>=0){int64_t x=A[i].s, y=-B[j].s; if(x<y)i++; else if(x>y)j--; else {uint64_t wa=0,wb=0; while(i<sa&&A[i].s==x)wa+=A[i++].w; while(j>=0&&-B[j].s==x)wb+=B[j--].w; tot+=(unsigned __int128)wa*wb;}}
    if(n%2==0) tot*=2; uint64_t T=1ull<<(n/2+1);
    printf("%d %llu%s\n",n,(unsigned long long)tot, tot==T?"  TRIVIAL_ONLY":""); fflush(stdout); free(A); free(B);}
  return 0;}

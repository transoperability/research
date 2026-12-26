#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef __int128 i128;
typedef unsigned long long u64;
static int n,m,h1,h2;
static i128 co[80];
static i128 bin[80][80];static int built=0;
static i128 *S;static uint32_t *M;static u64 *P;static u64 N2, pos_;

static i128 C(int a,int b){ if(b<0||b>a) return 0; return bin[a][b]; }
static void buildbin(void){ bin[0][0]=1; for(int i=1;i<80;i++){ bin[i][0]=1; for(int j=1;j<=i;j++) bin[i][j]=bin[i-1][j-1]+bin[i-1][j]; } built=1; }

static void dfs2w(int idx,i128 s,u64 w){
  if(idx==h2){ S[pos_]=s; M[pos_]= (uint32_t)w; pos_++; return; }
  i128 c=co[h1+idx+1];
  dfs2w(idx+1,s,w*2);
  dfs2w(idx+1,s+c,w);
  dfs2w(idx+1,s-c,w);
}
static i128 tmpS; static uint32_t tmpM;
static void swapE(i128 *S,uint32_t *M,long i,long j){ tmpS=S[i];S[i]=S[j];S[j]=tmpS; tmpM=M[i];M[i]=M[j];M[j]=tmpM; }
static void qs(i128 *S,uint32_t *M,long lo,long hi){
  while(lo<hi){
    long mid=(lo+hi)/2; i128 pv=S[mid];
    long i=lo,j=hi;
    while(i<=j){ while(S[i]<pv)i++; while(S[j]>pv)j--; if(i<=j){swapE(S,M,i,j);i++;j--;} }
    if(j-lo<hi-i){ qs(S,M,lo,j); lo=i; } else { qs(S,M,i,hi); hi=j; }
  }
}
static i128 total;
static void dfs1(int idx,i128 s,u64 w){
  if(idx==h1){
    i128 target=-s;
    long lo=0,hi=(long)N2-1,lo2=-1;
    while(lo<=hi){ long mid=(lo+hi)/2; if(S[mid]<target) lo=mid+1; else { if(S[mid]==target) lo2=(lo2<0||mid<lo2)?mid:lo2; hi=mid-1; } }
    if(lo2<0) return;
    long a=lo2,b=(long)N2-1,hi2=-1;
    lo=lo2;hi=(long)N2-1;
    while(lo<=hi){ long mid=(lo+hi)/2; if(S[mid]<=target){ if(S[mid]==target) hi2=mid; lo=mid+1;} else hi=mid-1; }
    if(hi2<0) return;
    a=lo2; b=hi2;
    u64 cnt = P[b+1]-P[a];
    total += (i128)w*(i128)cnt;
    return;
  }
  i128 c=co[idx+1];
  dfs1(idx+1,s,w*2);
  dfs1(idx+1,s+c,w);
  dfs1(idx+1,s-c,w);
}
int main(int argc,char**argv){
  if (argc != 2) { fprintf(stderr, "Usage: mitm_int128 n\n"); return 2; }
  n=atoi(argv[1]);
  if (n < 1 || n > 68) { fprintf(stderr, "Require 1 <= n <= 68\n"); return 2; }
  if(!built) buildbin();
  m=(n-1)/2+1;              /* number of folded slots w=1..m */
  for(int w=1;w<=m;w++){ int i=w-1; co[w]=C(n-1,i)-((i>0)?C(n-1,i-1):0); }
  h1=m/2; h2=m-h1;
  /* estimate N2=3^h2 */
  N2=1; for(int i=0;i<h2;i++) N2*=3;
  S=malloc((size_t)N2*sizeof(i128)); M=malloc((size_t)N2*4); P=malloc(((size_t)N2+1)*8);
  if(!S||!M||!P){ fprintf(stderr,"alloc fail N2=%llu\n",N2); return 3; }
  pos_=0; dfs2w(0,0,1);
  if(pos_!=N2){ fprintf(stderr,"enum mismatch %llu %llu\n",pos_,N2); return 4; }
  qs(S,M,0,(long)N2-1);
  P[0]=0; for(u64 i=0;i<N2;i++) P[i+1]=P[i]+M[i];
  total=0; dfs1(0,0,1);
  if(n%2==0) total*=2;      /* free middle bit */
  /* print i128 */
  char buf[64]; int p=0; i128 t=total; if(t==0){buf[p++]='0';} while(t>0){ buf[p++]='0'+(int)(t%10); t/=10; }
  printf("n=%d m=%d split=%d/%d N2=%llu a(n)=",n,m,h1,h2,N2);
  for(int i=p-1;i>=0;i--) putchar(buf[i]);
  printf("\n");
  return 0;
}

/* Second, independent count for Theorem B: for every word beta at Ulam distance exactly 2 from the identity,
   count e, h0, h1 directly from the definitions (no segments, no reduction). Upper bounds used for a host: 4n-3 (16 at n=5) for a cylinder, 4n-4 (15 at n=5) for a unit ball. usage: second_count n (n <= 13) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N 13
typedef unsigned char u8;
static int n;
/* distance through longest increasing subsequence of u^{-1} v */
static int dist(const u8*u,const u8*v){u8 p[N],t[N];int m=0;for(int i=0;i<n;i++)p[u[i]]=i;
 for(int i=0;i<n;i++){u8 x=p[v[i]];int a=0;while(a<m&&t[a]<x)a++;t[a]=x;if(a==m)m++;}return n-m;}
static int cmp(const void*a,const void*b){return memcmp(a,b,N);}
static u8 (*gen(const u8(*in)[N],long k,long*out))[N]{ /* all single-letter moves, sorted, unique */
 u8(*r)[N]=calloc((size_t)k*(n*n+1),N);long c=0;
 for(long i=0;i<k;i++){memcpy(r[c++],in[i],N);
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)if(a!=b){u8 w[N]={0},q[N]={0};int m=0;for(int j=0;j<n;j++)if(j!=a)w[m++]=in[i][j];
   int z=0;for(int j=0;j<n;j++)q[j]=j==b?in[i][a]:w[z++];memcpy(r[c++],q,N);}}
 qsort(r,c,N,cmp);long m=0;for(long i=0;i<c;i++)if(!m||memcmp(r[m-1],r[i],N))memcpy(r[m++],r[i],N);*out=m;return r;}
static int same(const u8*u,const u8*v,int a,int b){int i=0,j=0;for(;;){while(i<n&&(u[i]==a||u[i]==b))i++;while(j<n&&(v[j]==a||v[j]==b))j++;
  if(i==n||j==n)return i==n&&j==n;if(u[i++]!=v[j++])return 0;}}
int main(int c,char**v){n=atoi(v[1]);u8 id[1][N]={{0}};for(int i=0;i<n;i++)id[0][i]=i;
 long b1,b2;u8(*B1)[N]=gen((const u8(*)[N])id,1,&b1);u8(*B2)[N]=gen((const u8(*)[N])B1,b1,&b2);
 int me=0,mT=0,mh0=0,mh1=0;long nb=0;
 for(long x=0;x<b2;x++){const u8*be=B2[x];if(dist(id[0],be)!=2)continue;nb++;
  int h0=0,h1=0;int sa[N*N],sb[N*N];static u8 mu[400][N];
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(same(id[0],be,a,b)){sa[h0]=a;sb[h0++]=b;}
  for(long i=0;i<b1;i++)if(dist(B1[i],be)<=1)memcpy(mu[h1++],B1[i],N);
  int e=0;for(long g=0;g<b2;g++){const u8*w=B2[g];int in=0;for(int i=0;i<h0&&!in;i++)in=same(id[0],w,sa[i],sb[i]);if(in)continue;
   if(dist(w,be)>2)continue;for(int i=0;i<h1&&!in;i++)in=dist(w,mu[i])<=1;if(!in)e++;}
  int q=n==5?15:4*n-4, cy=n==5?16:4*n-3;int T=e+h0*cy+h1*q;
  if(e>me)me=e;if(T>mT)mT=T;if(h0>mh0)mh0=h0;if(h1>mh1)mh1=h1;}
 printf("n=%d ball1=%ld ball2=%ld betas=%ld max_e=%d (8n-21=%d) max_T=%d (32n-26=%d) max_h0=%d max_h1=%d %s\n",n,b1,b2,nb,me,8*n-21,mT,32*n-26,mh0,mh1,(me<=8*n-21&&mT<=32*n-26)?"OK":"VIOLATION");}

/* Exhaustive: all labelled graphs on n vertices (n<=8). Counts connected graphs and
   connected graphs with CS empty. No WLOG; optional Prop-1 skip only for speed (flag). */
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){
  int n=atoi(argv[1]); int useprop1=argc>2?atoi(argv[2]):0;
  int eu[64],ev[64],m=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){eu[m]=i;ev[m]=j;m++;}
  unsigned long long conn=0,empty=0,skipped=0,total=1ULL<<m;
  for(unsigned long long mask=0;mask<total;mask++){
    unsigned adj[16]={0};
    for(int k=0;k<m;k++) if(mask>>k&1){adj[eu[k]]|=1u<<ev[k];adj[ev[k]]|=1u<<eu[k];}
    /* connectivity */
    unsigned seen=1,fr=1;
    while(fr){unsigned nf=0;for(int v=0;v<n;v++) if(fr>>v&1) nf|=adj[v]; nf&=~seen; seen|=nf; fr=nf;}
    if(seen!=(1u<<n)-1) continue;
    conn++;
    if(useprop1){int big=0;for(int v=0;v<n;v++) if(2*__builtin_popcount(adj[v])>=n){big=1;break;} if(big){skipped++;continue;}}
    int D[16][16];
    for(int s=0;s<n;s++){for(int v=0;v<n;v++)D[s][v]=-1;D[s][s]=0;unsigned f=1u<<s,sn=f;int d=0;
      while(f){d++;unsigned nf=0;for(int v=0;v<n;v++) if(f>>v&1) nf|=adj[v]; nf&=~sn; sn|=nf; for(int v=0;v<n;v++) if(nf>>v&1) D[s][v]=d; f=nf;}}
    int anycs=0;
    for(int i=0;i<n&&!anycs;i++){int beaten=0;
      for(int j=0;j<n&&!beaten;j++){if(j==i)continue;int c=0;for(int k=0;k<n;k++) if(D[k][j]<D[k][i]) c++; if(2*c>n) beaten=1;}
      if(!beaten) anycs=1;}
    if(!anycs) empty++;
  }
  printf("n=%d labelled_connected=%llu prop1_skipped=%llu CS_empty=%llu\n",n,conn,skipped,empty);
  return 0;
}

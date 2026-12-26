#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cstdint>
using namespace std;
constexpr int N=15625;
using V=vector<int>;
vector<unsigned char> fb;
vector<array<int,7>> tree;
int ds[N][6],pw[6]={1,5,25,125,625,3125}; V hist;
void orbit(V&out) {
 array<V,6> opts,pattern; int prev[6];
 for(int j=0;j<6;j++){int mp[5]={-1,-1,-1,-1,-1};for(int h:hist){int d=ds[h][j];if(mp[d]<0){mp[d]=opts[j].size();opts[j].push_back(d);}pattern[j].push_back(mp[d]);}for(int d=0;d<5;d++)if(mp[d]<0){opts[j].push_back(d);break;}prev[j]=-1;for(int z=0;z<j;z++)if(pattern[j]==pattern[z])prev[j]=z;}
 int ix[6]={};auto go=[&](auto&&self,int j,int v)->void{if(j==6){out.push_back(v);return;}for(int i=(prev[j]<0?0:ix[prev[j]]);i<(int)opts[j].size();i++){ix[j]=i;self(self,j+1,v+pw[j]*opts[j][i]);}};go(go,0,0);}
FILE*proof;int depthtarget;vector<pair<int,int>> ha;int width; long nodes;
int cap(int k){int v=1;while(--k>0&&v<N)v=1+6*v;return v;}
int rec(const V&s,int k,bool root=false){
 if(s.empty())return -1;
 if((int)s.size()>cap(k))return -2;
 if(s.size()==1){int id=tree.size();tree.push_back({s[0],-1,-1,-1,-1,-1,-1});return id;}
 ++nodes;
 if(nodes%100000==0)fprintf(stderr,"nodes %ld k %d size %zu\n",nodes,k,s.size());
 if((int)s.size()<=k){int q=s[0],id=tree.size();tree.push_back({q,-1,-1,-1,-1,-1,-1});array<V,6> parts;for(int x:s)if(x!=q)parts[fb[q*N+x]].push_back(x);hist.push_back(q);for(int a=0;a<6;a++)tree[id][1+a]=rec(parts[a],k-1);hist.pop_back();return id;}
 V qs;orbit(qs);
 vector<pair<long long,int>> best;
 for(int q:qs){
   const auto row=&fb[q*N];int h[7]={}; for(int x:s)++h[row[x]];
   int mx=*max_element(h,h+6);if(mx>cap(k-1)||mx==(int)s.size())continue;
   long long sum=0;for(int i=0;i<6;i++)sum+=(long long)h[i]*h[i];
   if(k==2){int id=tree.size();tree.push_back({q,-1,-1,-1,-1,-1,-1});for(int x:s)if(x!=q){int child=tree.size();tree.push_back({x,-1,-1,-1,-1,-1,-1});tree[id][1+row[x]]=child;}return id;}
   best.emplace_back((long long)mx*1000000000LL+sum*2-h[6],q);
 }
 int limit=min((int)best.size(),width);
 partial_sort(best.begin(),best.begin()+limit,best.end());
 for(int i=0;i<limit;i++){
  int q=best[i].second;int id=tree.size();tree.push_back({q,-1,-1,-1,-1,-1,-1});
  array<V,6> parts;for(int x:s){int a=fb[q*N+x];if(a<6)parts[a].push_back(x);}
  array<int,6> order={0,1,2,3,4,5};sort(order.begin(),order.end(),[&](int a,int b){return parts[a].size()>parts[b].size();});
  hist.push_back(q);bool ok=true;
  for(int a:order){ha.emplace_back(q,a);int ch=rec(parts[a],k-1);ha.pop_back();if(root)fprintf(stderr,"first answer %d size %zu result %d nodes %ld\n",a,parts[a].size(),ch,nodes);if(ch==-2){for(auto [pq,pa]:ha)fprintf(proof,"%d:%d ",pq,pa);fprintf(proof,"| %d:%d\n",q,a);ok=false;break;}tree[id][1+a]=ch;}
  hist.pop_back();if(ok)return id;tree.resize(id);
 }
 for(auto [pq,pa]:ha)fprintf(proof,"%d:%d ",pq,pa);fputs("| END\n",proof);return -2;
}
int main(int argc,char**argv){
 if(argc!=4)return 2;proof=fopen("lower.trace","wx");if(!proof)return 2;int k=atoi(argv[1]);width=atoi(argv[2]);
 fb.resize((size_t)N*N);int small[125][125];for(int i=0;i<125;i++)for(int j=0;j<125;j++)small[i][j]=(i%5==j%5)+(i/5%5==j/5%5)+(i/25==j/25);
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)fb[i*N+j]=small[i/125][j/125]+small[i%125][j%125];
 for(int q=0;q<N;q++)for(int j=0;j<6;j++)ds[q][j]=q/pw[j]%5; V s(N);iota(s.begin(),s.end(),0);
 if(rec(s,k,true)<0){puts("UNKNOWN");return 1;}
 FILE*f=fopen(argv[3],"wx");if(!f)return 2;for(auto node:tree){for(int x:node)fprintf(f,"%d ",x);fputc('\n',f);}fclose(f);printf("FOUND %zu\n",tree.size());
}

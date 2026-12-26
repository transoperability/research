// Independent proof consumer. No minimax, no hints or solver code. Read the DAG on stdin.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>
using V=std::vector<int>;
void require(bool condition,const char* msg){if(!condition)throw std::runtime_error(msg);}
struct Node{int depth;V members;};
int main(int argc,char**argv){
 if(argc!=3)return 2;
 int p;std::cin>>p;require(p==std::stoi(argv[1])&&p>1&&p<=18,"dimension");int n=1<<p;
 std::vector<unsigned char> wt(n);
 for(int v=0;v<n;v++)wt[v]=__builtin_popcount(v);
 std::vector<Node> verified;
 int nodes=0;long long implicit=0, explicit_edges=0;std::string tag;
 while(std::cin>>tag && tag=="N"){
  int id,d,m;std::cin>>id>>d>>m;
  require(id==nodes++ && d>=2 && d<=std::stoi(argv[2])-1 && m>0 && m<=n,"node header");
  V S(m);for(auto &s:S){std::cin>>s;require(s>=0&&s<n&&wt[s]==p/2,"wrong sphere");}
  require(std::is_sorted(S.begin(),S.end())&&std::adjacent_find(S.begin(),S.end())==S.end(),"duplicate/unsorted secrets");
  int h;std::cin>>h;require(h>0 && h<=std::stoi(argv[2]),"history length");
  V patterns(p);
  for(int i=0;i<h;i++){int q;std::cin>>q;require(q>=0&&q<n,"bad history");for(int j=0;j<p;j++)patterns[j]=2*patterns[j]+((q>>j)&1);}
  // Invariance follows from adjacent transpositions generating each symmetric group.
  V earlier(p,-1);for(int i=0;i<p;i++)for(int j=0;j<i;j++)if(patterns[j]==patterns[i])earlier[i]=j;
  for(int i=0;i<p;i++)if(earlier[i]>=0){
   int j=earlier[i];for(int s:S)if(((s>>i)^(s>>j))&1)
    require(std::binary_search(S.begin(),S.end(),s^(1<<i)^(1<<j)),"unsound symmetry");
  }
  int e;std::cin>>e;require(e>=0&&e<=n,"edge count");
  std::unordered_map<int,std::pair<int,int>> edges;
  for(int i=0;i<e;i++){
   int q,r,child;std::cin>>q>>r>>child;
   require(q>=0&&q<n&&r>=0&&r<=p&&child>=0&&child<id,"bad edge");
   require(edges.emplace(q,std::make_pair(r,child)).second,"duplicate edge");
  }
  int max_leaves=1;
  for(int k=0;k<d-2;k++)max_leaves*=1+p/2;
  // Generate prefix shape in each coordinate group directly by adding coordinates;
  // this differs from the producer's Cartesian product of group prefixes.
  V representatives{0};
  for(int i=0;i<p;i++){
   int prev=earlier[i],size=representatives.size();
   for(int j=0;j<size;j++){
    int q=representatives[j];if(wt[q]>=p/2)continue;
    if(prev<0 || q&(1<<prev))representatives.push_back(q|(1<<i));
   }
  }
  for(int q:representatives){
   auto edge=edges.find(q);
   if(edge!=edges.end()){
    auto [r,child]=edge->second;
    V actual;for(int s:S)if(wt[s^q]==r)actual.push_back(s);
    require(actual.size()>1 && actual==verified[child].members && verified[child].depth==d-1,"child mismatch");
    edges.erase(edge);explicit_edges++;
   }else{
    std::array<int,20> counts{};bool too_large=false;
    for(int s:S)if(++counts[wt[q^s]]>max_leaves){too_large=true;break;}
    require(too_large,"unproven query");implicit++;
   }
  }
  require(edges.empty(),"extraneous edge");verified.push_back({d,std::move(S)});
 }
 int root=-1;std::cin>>root;require(tag=="ROOT"&&root>=0&&root<int(verified.size()),"bad root");
 require(verified[root].depth==std::stoi(argv[2])-1,"wrong root budget");
 V expected;for(int s=0;s<n;s++)if(wt[s]==p/2)expected.push_back(s);
 require(verified[root].members==expected,"wrong root secrets");
 require(!(std::cin>>tag),"trailing data");
 std::cout<<"PASS p="<<p<<" full game cannot finish in "<<argv[2]<<" turns. root secrets="<<expected.size()
          <<" verified nodes="<<nodes<<" implicit cardinality obstructions="<<implicit<<" explicit child edges="<<explicit_edges<<"\n";
}

// Independent strict streaming consumer of the text DAG format.
// No producer code linked. Counts use inclusion-exclusion; queries use cell prefixes.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using U=uint32_t; using L=long long;
int pc(U a){return __builtin_popcount(a);}
void need(bool b,const std::string& s){if(!b)throw std::runtime_error(s);}
L binom[21][21];
struct State{int d;U a;std::vector<U> h;};
struct Node{int k;State s;};
bool same(const State& x,const State& y){return x.d==y.d&&x.a==y.a&&x.h==y.h;}
// The polynomial product prod_h(1 - indicator[no defective in h]).
struct Counter{
 int d;U active; std::vector<std::pair<U,L>> terms;
 Counter(const State& s):d(s.d),active(s.a){
  std::map<U,L> t{{0,1}};
  for(U h:s.h){auto next=t;for(auto [u,c]:t)next[u|h]-=c;t=std::move(next);}
  for(auto [u,c]:t)if(c)terms.push_back({u,c});
 }
 L operator()(U a)const{
  L total=0;
  for(auto [u,c]:terms){int n=pc(a&~u);if(d>=0&&d<=n)total+=c*binom[n][d];}
  return total;
 }
};
State child(State s,U q,int side){
 if(side)s.h.push_back(q);else s.a &= ~q;
 while(true){
  for(U& h:s.h)h &= s.a;
  need(std::find(s.h.begin(),s.h.end(),0)==s.h.end(),"empty positive clause");
  auto it=std::find_if(s.h.begin(),s.h.end(),[](U h){return pc(h)==1;});
  if(it==s.h.end())break;
  U bit=*it;s.a &= ~bit;--s.d;need(s.d>=0,"negative residual d");
  s.h.erase(std::remove_if(s.h.begin(),s.h.end(),[&](U h){return h&bit;}),s.h.end());
 }
 need(s.d<=pc(s.a),"too few active items");
 need(s.d!=0||s.h.empty(),"d=0 positive clause");
 std::sort(s.h.begin(),s.h.end(),[](U x,U y){return pc(x)!=pc(y)?pc(x)<pc(y):x<y;});
 std::vector<U> minimal;
 for(U h:s.h){bool redundant=false;for(U g:minimal)if((h&g)==g)redundant=true;if(!redundant)minimal.push_back(h);}
 s.h=std::move(minimal);
 return s;
}
State canon(State s){
 std::vector<std::pair<uint64_t,int>> signatures;
 need(s.h.size()<63,"too many clauses");
 for(int i=0;i<20;++i)if(s.a>>i&1){uint64_t sig=0;for(size_t j=0;j<s.h.size();++j)if(s.h[j]>>i&1)sig|=uint64_t(1)<<j;signatures.push_back({sig,i});}
 std::sort(signatures.begin(),signatures.end());
 int index[20];std::fill(index,index+20,-1);
 for(size_t j=0;j<signatures.size();++j)index[signatures[j].second]=j;
 for(U& h:s.h){U out=0;for(int i=0;i<20;++i)if(h>>i&1){need(index[i]>=0,"inactive clause bit");out|=U(1)<<index[i];}h=out;}
 s.a=(U(1)<<signatures.size())-1;std::sort(s.h.begin(),s.h.end());return s;
}
std::vector<std::vector<U>> prefixes(const State& s){
 std::map<uint64_t,std::vector<int>> cells;
 need(s.h.size()<63,"too many clauses");
 for(int i=0;i<20;++i)if(s.a>>i&1){uint64_t sig=0;for(size_t j=0;j<s.h.size();++j)if(s.h[j]>>i&1)sig|=uint64_t(1)<<j;cells[sig].push_back(i);}
 std::vector<std::vector<U>> out;
 for(auto& [sig,items]:cells){U x=0;std::vector<U> p{0};for(int i:items){x|=U(1)<<i;p.push_back(x);}out.push_back(std::move(p));}return out;
}
bool representative(U q,const std::vector<std::vector<U>>& cells){
 U unionmask=0;for(const auto& c:cells){U part=q&c.back();if(std::find(c.begin(),c.end(),part)==c.end())return false;unionmask|=c.back();}return (q&~unionmask)==0;
}
int main(int argc,char** argv){
 try{
  for(int n=0;n<=20;++n){binom[n][0]=1;for(int d=1;d<=n;++d)binom[n][d]=n?binom[n-1][d-1]+binom[n-1][d]:0;}
  std::string cert_path;
  int n=20,d=6,k=15;
  State expected{d,(U(1)<<n)-1,{}};
  if(argc==1){
   cert_path=std::ifstream("V15_AUTO_v01.cert").good()?"V15_AUTO_v01.cert":"hhw7/V15_AUTO_v01.cert";
   expected.h={7,25};
  }else{
   need(argc>=6,"usage cert n d k H...");
   cert_path=argv[1];
   n=std::stoi(argv[2]);d=std::stoi(argv[3]);k=std::stoi(argv[4]);need(n>0&&n<=20,"n range");
   expected={d,(U(1)<<n)-1,{}};
   for(int i=5;i<argc;++i)expected.h.push_back(std::stoul(argv[i]));
  }
  expected=canon(expected);
  std::ifstream file(cert_path);need(bool(file),"open input");
  std::string line,word,extra;need(bool(std::getline(file,line)),"header missing");std::istringstream header(line);int root,total;
  need(bool(header>>word)&&word=="ROOT"&&bool(header>>root>>word)&&word=="NODES"&&bool(header>>total)&&!(header>>extra),"header syntax");
  need(root>=0&&root<total&&total>0,"root index");std::vector<Node> nodes;nodes.reserve(total);
  L references=0,info=0,branches=0,uninformative=0,info_child=0,dag_child=0,maxh=0,reachable=0;
  std::vector<std::vector<int>> edges;edges.reserve(total);
  for(int id=0;id<total;++id){
   need(bool(std::getline(file,line)),"truncated nodes");std::istringstream row(line);int nid,nk,nd,nh;U a;
   need(bool(row>>word)&&word=="N"&&bool(row>>nid>>nk>>nd>>a>>nh),"node syntax");
   need(nid==id,"node order/duplicate");need(nk>=0&&nk<=20&&nd>=0&&nd<=pc(a)&&a<(U(1)<<20)&&nh>=0&&nh<=20,"state range");
   State s{nd,a,{}};for(int j=0;j<nh;++j){U h;need(bool(row>>h)&&h!=0&&(h&~a)==0,"clause syntax");s.h.push_back(h);}
   need(std::is_sorted(s.h.begin(),s.h.end())&&std::adjacent_find(s.h.begin(),s.h.end())==s.h.end(),"clause order");
   maxh=std::max(maxh,L(nh));Counter count(s);L nc=count(a);need(nc>=2,"nontrivial obstruction required");
   need(bool(row>>word),"missing node kind");std::vector<int> children;
   if(word=="INFO"){need(nc>(L(1)<<nk),"INFO bound false");++info;}
   else if(word=="AUTO"){
    need(nk>=1,"AUTO budget");++branches;L nr;need(bool(row>>nr)&&nr>=0,"AUTO ref count");
    auto cells=prefixes(s);std::map<U,std::pair<int,int>> explicit_refs;
    for(L j=0;j<nr;++j){
     std::string ref;need(bool(row>>ref),"missing AUTO ref");auto c1=ref.find(':'),c2=ref.find(':',c1+1);
     need(c1!=std::string::npos&&c2!=std::string::npos&&ref.find(':',c2+1)==std::string::npos,"AUTO ref syntax");
     U q=std::stoul(ref.substr(0,c1));int side=std::stoi(ref.substr(c1+1,c2-c1-1)),cid=std::stoi(ref.substr(c2+1));
     need((side==0||side==1)&&q&&q!=a&&representative(q,cells)&&explicit_refs.emplace(q,std::make_pair(side,cid)).second,"AUTO invalid/duplicate query/side");
     need(cid>=0&&cid<id,"AUTO DAG child/order");State cs=canon(child(s,q,side));
     need(nodes[cid].k==nk-1&&same(nodes[cid].s,cs),"AUTO child state/budget mismatch");children.push_back(cid);++dag_child;
    }
    bool informative_seen=false;
    auto enumerate=[&](auto& self,size_t g,U q)->void{
     if(g<cells.size()){for(U x:cells[g])self(self,g+1,q|x);return;}
     if(!q||q==a)return;++references;
     L neg=count(a&~q),pos=nc-neg;need(neg>=0&&pos>=0,"AUTO bad count");
     if(explicit_refs.count(q)){informative_seen|=neg>0&&pos>0;return;}
     if(!neg||!pos){++uninformative;return;}
     informative_seen=true;
     need(std::max(neg,pos)>(L(1)<<(nk-1)),"AUTO missing hard child");++info_child;
    };
    enumerate(enumerate,0,0);need(informative_seen,"AUTO no informative query");
   }
   else{
    need(word=="BRANCH"&&nk>=1,"node kind/budget");++branches;L nr;need(bool(row>>nr)&&nr>=0,"ref count");
    auto cells=prefixes(s);L expected_count=1;for(auto& c:cells)expected_count*=c.size();expected_count-=2;
    need(nr==expected_count,"missing/extra representatives");std::set<U> seen;bool informative_seen=false;
    for(L j=0;j<nr;++j){std::string ref;need(bool(row>>ref),"missing ref");auto c1=ref.find(':'),c2=ref.find(':',c1+1);
     need(c1!=std::string::npos&&c2!=std::string::npos&&ref.find(':',c2+1)==std::string::npos,"ref syntax");
     U q=std::stoul(ref.substr(0,c1));int side=std::stoi(ref.substr(c1+1,c2-c1-1)),cid=std::stoi(ref.substr(c2+1));
     need((side==0||side==1)&&q&&q!=a&&representative(q,cells)&&seen.insert(q).second,"invalid/duplicate query/side");++references;
     if(cid==-3||cid==-1){L neg=count(a&~q),pos=nc-neg;need(neg>=0&&pos>=0,"bad count");
      if(cid==-3){need((side==0?neg:pos)==nc,"uninformative claim false");++uninformative;}
      else{need((side==0?neg:pos)>(L(1)<<(nk-1)),"child INFO false");informative_seen|=(neg>0&&pos>0);++info_child;}
     }else{need(cid>=0&&cid<id,"DAG child/order");State cs=canon(child(s,q,side));need(nodes[cid].k==nk-1&&same(nodes[cid].s,cs),"child state/budget mismatch");children.push_back(cid);++dag_child;informative_seen=true;}
    }
    need(informative_seen,"no informative query");
   }
   need(!(row>>extra),"trailing node tokens");nodes.push_back({nk,std::move(s)});edges.push_back(std::move(children));
   if(id&&id%20000==0)std::cerr<<"checked "<<id<<"/"<<total<<" refs="<<references<<"\n";
  }
  need(!std::getline(file,line),"trailing lines");need(nodes[root].k==k&&same(nodes[root].s,expected),"root contract mismatch");
  std::vector<char> visited(total,0);std::vector<int> todo{root};while(!todo.empty()){int i=todo.back();todo.pop_back();if(visited[i])continue;visited[i]=1;++reachable;for(int j:edges[i])todo.push_back(j);}
  std::cout<<"{\"status\":\"PASS\",\"nodes\":"<<total<<",\"root\":"<<root<<",\"reachable\":"<<reachable<<",\"k\":"<<k<<",\"info_nodes\":"<<info<<",\"branch_nodes\":"<<branches<<",\"references\":"<<references<<",\"uninformative\":"<<uninformative<<",\"info_child\":"<<info_child<<",\"dag_child\":"<<dag_child<<",\"max_clauses\":"<<maxh<<"}\n";
 }catch(const std::exception& e){std::cerr<<"REJECT "<<e.what()<<"\n";return 2;}
}

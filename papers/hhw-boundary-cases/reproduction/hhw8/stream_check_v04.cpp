#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
using U=uint32_t; using I=int64_t;
struct St {int n,d,k; std::vector<U> h;};
struct Meta {U off; uint16_t len; uint8_t n,d,k;};
struct E {U q;int b,id;};
I choose[25][25];
int pc(U x){return __builtin_popcount(x);}
void need(bool x,const std::string& m){if(!x)throw std::runtime_error(m);}
int number(const std::string&s,size_t&p){need(p<s.size()&&isdigit(s[p]),"expected unsigned integer");int v=0;while(p<s.size()&&isdigit(s[p]))v=v*10+s[p++]-'0';return v;}
size_t field(const std::string&s,const std::string&key){size_t p=s.find("\""+key+"\":");need(p!=s.npos,"missing field "+key);return p+key.size()+3;}
int num(const std::string&s,const std::string&key){size_t p=field(s,key);return number(s,p);}
std::vector<U> arr(const std::string&s,const std::string&key){size_t p=field(s,key);need(s[p++]=='[',"array");std::vector<U>v;while(s[p]!=']'){v.push_back(number(s,p));if(s[p]!=']')need(s[p++]==',',"comma");}return v;}
std::string kind(const std::string&s){size_t p=field(s,"kind");need(s[p++]=='"',"kind");return s.substr(p,s.find('"',p)-p);}
std::vector<E> edges(const std::string&s){size_t p=field(s,"edges");need(s[p++]=='[',"edges");std::vector<E>v;while(s[p]!=']'){need(s[p++]=='[',"edge");E e;e.q=number(s,p);need(s[p++]==',',"edge comma");e.b=number(s,p);need(s[p++]==',',"edge comma");e.id=number(s,p);need(s[p++]==']',"edge end");v.push_back(e);if(s[p]!=']')need(s[p++]==',',"edge separator");}return v;}
St child(St s,U q,int b){
 U a=(1u<<s.n)-1;if(b)s.h.push_back(q);else a&=~q;
 bool again=true;while(again){again=false;for(U&h:s.h)h&=a;for(U h:s.h){need(h,"empty pool");if(pc(h)==1){a&=~h;--s.d;std::vector<U>v;for(U g:s.h)if(!(g&h))v.push_back(g);s.h=v;again=true;break;}}}
 need(s.d>=0&&s.d<=pc(a),"impossible child");
 std::sort(s.h.begin(),s.h.end(),[](U x,U y){return pc(x)!=pc(y)?pc(x)<pc(y):x<y;});
 std::vector<U>hs;for(U h:s.h){bool redundant=false;for(U g:hs)if((g&h)==g)redundant=true;if(!redundant)hs.push_back(h);}
 std::map<uint64_t,std::vector<int>>g;for(int i=0;i<s.n;i++)if(a>>i&1){uint64_t sig=0;for(size_t j=0;j<hs.size();j++)if(hs[j]>>i&1)sig|=1ull<<j;g[sig].push_back(i);}
 std::array<int,24>to{};int n=0;for(auto&kv:g)for(int i:kv.second)to[i]=n++;
 for(U&h:hs){U v=0;for(int i=0;i<s.n;i++)if(h>>i&1)v|=1u<<to[i];h=v;}
 std::sort(hs.begin(),hs.end());return {n,s.d,s.k-1,hs};
}
struct Counter{
 St s;std::vector<std::pair<U,I>> t;
 Counter(const St&x):s(x){std::map<U,I>m{{0,1}};for(U h:x.h){auto prev=m;for(auto&kv:prev)m[kv.first|h]-=kv.second;}for(auto&kv:m)if(kv.second)t.push_back(kv);}
 I count(U q=0){I v=0;for(auto&kv:t){int avail=s.n-pc(kv.first|q);if(avail>=s.d)v+=kv.second*choose[avail][s.d];}return v;}
 std::vector<U>valid(){
  I total=count(),half=1ll<<(s.k-1);std::map<uint64_t,std::vector<int>>g;
  for(int i=0;i<s.n;i++){uint64_t sig=0;for(size_t j=0;j<s.h.size();j++)if(s.h[j]>>i&1)sig|=1ull<<j;g[sig].push_back(i);}
  std::vector<std::vector<U>>groups;for(auto&kv:g){std::vector<U>v{0};for(int i:kv.second)v.push_back(v.back()|(1u<<i));groups.push_back(v);}
  std::vector<U>out;std::function<void(size_t,U)>go=[&](size_t j,U q){I neg=count(q);if(total-neg>half)return;if(j==groups.size()){if(neg>0&&neg<total&&neg<=half)out.push_back(q);return;}for(U p:groups[j])go(j+1,q|p);};go(0,0);std::sort(out.begin(),out.end());return out;
 }
};
bool lower(const St&s,const std::string&kind,const std::vector<U>&src){
 need(src.size()==3,"M source");int d=src[0],n=src[1],b=src[2];
 const std::vector<std::array<int,3>>allowed{{3,14,10},{4,15,12},{4,17,13},{5,17,15},{6,18,17},{6,20,18},{7,19,18},{7,20,19},{7,21,20}};
 need(std::find(allowed.begin(),allowed.end(),std::array<int,3>{d,n,b})!=allowed.end(),"M premise unknown");
 if(kind=="M")return s.d==d&&s.n>=n&&s.k<b&&s.h.empty();
 // Restrict actual pools to triples; overlap 0/1 uses U7/V7, 2 uses Leu2.8, 3 uses S7.
 auto pools_ok=[](const std::vector<U>&h,int m){if((int)h.size()!=m)return false;for(U a:h)if(pc(a)<3)return false;return true;};
 if(kind=="M_H1")return (d==5&&n==17&&b==15&&s.d==5&&s.n>=17&&s.k<14&&pools_ok(s.h,1)) || (d==6&&n==20&&b==18&&s.d==6&&s.n>=20&&s.k<17&&pools_ok(s.h,1));
 if(kind=="M_H2"||kind=="M_H2_DISJ")return d==6&&n==20&&b==18&&s.d==6&&s.n>=20&&s.k<16&&pools_ok(s.h,2);
 if(kind=="M_FIX1_H2"||kind=="M_FIX1_H1"||kind=="M_FIX1"){
  int m=kind=="M_FIX1_H2"?2:kind=="M_FIX1_H1"?1:0;
  if((m!=1&&m!=2)||d!=6||n!=20||b!=18||s.d!=7||s.n-1<20||s.k>=(m==1?17:16))return false;
  for(int i=0;i<s.n;i++){std::vector<U>h;for(U a:s.h)if(!(a>>i&1))h.push_back(a);if(pools_ok(h,m))return true;}
 }
 return false;
}
int main(int argc,char**argv){
 size_t idx=0;auto t0=std::chrono::steady_clock::now();
 try{
 for(int n=0;n<=24;n++){choose[n][0]=1;for(int d=1;d<=n;d++)choose[n][d]=n?choose[n-1][d-1]+choose[n-1][d]:0;}
 if(argc==1){
  St s1{23,7,17,{7,56,200,784}}; s1=child(s1,0,0); Counter c1(s1);
  St s2{23,7,16,{7,56,448,9}}; s2=child(s2,0,0); Counter c2(s2);
  need(c1.count()>0&&c2.count()>0,"self-test count failed");
  std::cout<<"PASS self-test n1="<<s1.n<<" c1="<<c1.count()<<" n2="<<s2.n<<" c2="<<c2.count()<<"\n";
  return 0;
 }
 std::ifstream f(argv[1]);need(bool(f),"open input");std::string line;std::getline(f,line);int root=num(line,"root");
 std::vector<Meta>nodes;std::vector<U>pools;uint64_t total_edges=0;std::map<std::string,uint64_t>kinds;
 while(std::getline(f,line)){
  if(line.empty()||line[0]!='{')continue;
  St s{num(line,"n"),num(line,"d"),num(line,"k"),arr(line,"H")};
  need(s.n<=23&&s.d>=0&&s.d<=s.n&&s.k>=0&&s.k<=23&&s.h.size()<63,"bounds");for(U h:s.h)need(h&&h<(1u<<s.n),"pool bounds");
  std::string ty=kind(line);kinds[ty]++;Counter c(s);I nc=c.count();
  if(ty=="count")need(nc>(1ll<<s.k),"count leaf");
  else if(ty=="auto"){
   need(nc>=2&&s.k>=2,"auto base");auto es=edges(line);auto qs=c.valid();std::vector<U>eq;
   for(E e:es){need(e.b==0||e.b==1,"bad side");need(e.q&&e.q<(1u<<s.n),"q bounds");need(e.id>=0&&(size_t)e.id<idx,"non-backward edge");eq.push_back(e.q);St ch=child(s,e.q,e.b);auto m=nodes[e.id];need(ch.n==m.n&&ch.d==m.d&&ch.k==m.k&&ch.h.size()==m.len,"child scalar");need(std::equal(ch.h.begin(),ch.h.end(),pools.begin()+m.off),"child pools");}
   std::sort(eq.begin(),eq.end());need(eq==qs,"all-query coverage");total_edges+=es.size();
  }else need(lower(s,ty,arr(line,"source")),"external lower leaf");
  need(pools.size()<=UINT32_MAX,"pool index overflow");nodes.push_back({(U)pools.size(),(uint16_t)s.h.size(),(uint8_t)s.n,(uint8_t)s.d,(uint8_t)s.k});pools.insert(pools.end(),s.h.begin(),s.h.end());
  idx++;if(idx%1000000==0)std::cout<<"checked="<<idx<<" edges="<<total_edges<<std::endl;
 }
 need(root>=0&&(size_t)root<nodes.size(),"root index");
 St expected{23,7,17,{7,56,200,784}};expected=child(expected,0,0);
 if(argc>=3){std::string a=argv[2];expected={num(a,"n"),num(a,"d"),num(a,"k"),arr(a,"H")};}
 auto m=nodes[root];need(expected.n==m.n&&expected.d==m.d&&expected.k==m.k&&expected.h.size()==m.len&&std::equal(expected.h.begin(),expected.h.end(),pools.begin()+m.off),"root mismatch");
 std::cout<<"PASS nodes="<<idx<<" edges="<<total_edges<<" root="<<root<<"\n";for(auto&kv:kinds)std::cout<<kv.first<<"="<<kv.second<<"\n";
 }catch(std::exception&e){std::cerr<<"FAIL node="<<idx<<" "<<e.what()<<"\n";return 1;}
}

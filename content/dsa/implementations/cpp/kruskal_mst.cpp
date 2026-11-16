#include <algorithm>
#include <iostream>
#include <numeric>
#include <tuple>
#include <vector>
struct DSU{std::vector<int>p,r;DSU(int n):p(n),r(n){std::iota(p.begin(),p.end(),0);}int find(int x){return p[x]==x?x:p[x]=find(p[x]);}bool join(int a,int b){a=find(a);b=find(b);if(a==b)return false;if(r[a]<r[b])std::swap(a,b);p[b]=a;if(r[a]==r[b])r[a]++;return true;}};
int main(){std::vector<std::tuple<int,int,int>>e{{0,1,1},{1,2,2},{0,2,4},{2,3,3},{1,3,6}};std::sort(e.begin(),e.end(),[](auto a,auto b){return std::get<2>(a)<std::get<2>(b);});DSU d(4);int total=0;for(auto [u,v,w]:e)if(d.join(u,v))total+=w;std::cout<<total<<'\n';}

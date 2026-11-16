#include <functional>
#include <iostream>
#include <limits>
#include <queue>
#include <string>
#include <tuple>
#include <utility>
#include <vector>
int main(){using P=std::pair<int,int>;std::vector<std::vector<P>>g(5);for(auto [u,v,w]:std::vector<std::tuple<int,int,int>>{{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5},{3,4,3}})g[u].push_back({v,w});const int INF=std::numeric_limits<int>::max();std::vector<int>d(5,INF);d[0]=0;std::priority_queue<P,std::vector<P>,std::greater<P>>q;q.push({0,0});while(!q.empty()){auto [cost,u]=q.top();q.pop();if(cost!=d[u])continue;for(auto [v,w]:g[u])if(cost+w<d[v]){d[v]=cost+w;q.push({d[v],v});}}for(int i=0;i<5;i++)std::cout<<(i?" ":"")<<(d[i]==INF?"INF":std::to_string(d[i]));std::cout<<'\n';}

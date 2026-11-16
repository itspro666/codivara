#include <functional>
#include <iostream>
#include <queue>
#include <vector>
int main(){int n=5;std::vector<std::vector<int>>g(n);std::vector<int>d(n);for(auto [u,v]:std::vector<std::pair<int,int>>{{0,1},{0,2},{1,3},{2,3},{3,4}}){g[u].push_back(v);d[v]++;}std::priority_queue<int,std::vector<int>,std::greater<int>>q;for(int i=0;i<n;i++)if(!d[i])q.push(i);std::vector<int>o;while(!q.empty()){int u=q.top();q.pop();o.push_back(u);for(int v:g[u])if(--d[v]==0)q.push(v);}for(std::size_t i=0;i<o.size();++i)std::cout<<(i?" ":"")<<o[i];std::cout<<'\n';}

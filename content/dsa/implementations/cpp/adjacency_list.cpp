#include <algorithm>
#include <iostream>
#include <vector>
int main(){std::vector<std::vector<int>>g(4);for(auto [u,v]:std::vector<std::pair<int,int>>{{0,2},{0,1},{2,3}})g[u].push_back(v);for(int i=0;i<4;++i){std::sort(g[i].begin(),g[i].end());std::cout<<i<<":";if(g[i].empty())std::cout<<" -";else for(int v:g[i])std::cout<<' '<<v;std::cout<<'\n';}}

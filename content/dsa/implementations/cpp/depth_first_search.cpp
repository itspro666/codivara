#include <iostream>
#include <vector>
void dfs(int u,const std::vector<std::vector<int>>&g,std::vector<bool>&seen,std::vector<int>&out){seen[u]=true;out.push_back(u);for(int v:g[u])if(!seen[v])dfs(v,g,seen,out);}
int main(){std::vector<std::vector<int>>g{{1,2},{0,3},{0,4},{1},{2}};std::vector<bool>s(g.size());std::vector<int>o;dfs(0,g,s,o);for(std::size_t i=0;i<o.size();++i)std::cout<<(i?" ":"")<<o[i];std::cout<<'\n';}

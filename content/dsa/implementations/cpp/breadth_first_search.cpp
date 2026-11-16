#include <iostream>
#include <queue>
#include <vector>
int main(){std::vector<std::vector<int>>g{{1,2},{0,3},{0,3},{1,2,4},{3}};std::vector<bool>seen(g.size());std::queue<int>q;q.push(0);seen[0]=true;bool first=true;while(!q.empty()){int u=q.front();q.pop();if(!first)std::cout<<' ';first=false;std::cout<<u;for(int v:g[u])if(!seen[v]){seen[v]=true;q.push(v);}}std::cout<<'\n';}

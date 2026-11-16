#include <iostream>
#include <stack>
#include <vector>
int main(){std::vector<int>v{2,1,2,4,3},o(v.size(),-1);std::stack<int>s;for(int i=0;i<(int)v.size();++i){while(!s.empty()&&v[s.top()]<v[i]){o[s.top()]=v[i];s.pop();}s.push(i);}for(std::size_t i=0;i<o.size();++i)std::cout<<(i?" ":"")<<o[i];std::cout<<'\n';}

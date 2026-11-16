#include <algorithm>
#include <iostream>
#include <vector>
int main(){std::vector<int>v{-2,1,-3,4,-1,2,1,-5,4};int cur=v[0],best=v[0];for(std::size_t i=1;i<v.size();++i){cur=std::max(v[i],cur+v[i]);best=std::max(best,cur);}std::cout<<best<<'\n';}

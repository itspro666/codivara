#include <iostream>
#include <vector>
int main(){std::vector<int>v{64,25,12,22,11};for(std::size_t i=0;i<v.size();++i){std::size_t m=i;for(std::size_t j=i+1;j<v.size();++j)if(v[j]<v[m])m=j;std::swap(v[i],v[m]);}for(std::size_t i=0;i<v.size();++i)std::cout<<(i?" ":"")<<v[i];std::cout<<'\n';}

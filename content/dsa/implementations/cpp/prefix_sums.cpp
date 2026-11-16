#include <iostream>
#include <vector>
int main(){std::vector<int>a{3,-2,5,1,6},p(a.size()+1);for(std::size_t i=0;i<a.size();++i)p[i+1]=p[i]+a[i];int l=1,r=3;std::cout<<p[r+1]-p[l]<<'\n';}

#include <iostream>
#include <vector>
int sum(const std::vector<int>&a,std::size_t i){return i==a.size()?0:a[i]+sum(a,i+1);}
int main(){std::cout<<sum({1,-2,3,4,5},0)<<'\n';}

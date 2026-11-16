#include <algorithm>
#include <iostream>
#include <vector>
int main(){std::vector<int>v{-5,2,-5,0,2,-1};int lo=*std::min_element(v.begin(),v.end()),hi=*std::max_element(v.begin(),v.end());std::vector<int>c(hi-lo+1);for(int x:v)++c[x-lo];bool first=true;for(int i=0;i<(int)c.size();++i)for(int j=0;j<c[i];++j){if(!first)std::cout<<' ';first=false;std::cout<<i+lo;}std::cout<<'\n';}

#include <algorithm>
#include <iostream>
#include <vector>
int main(){std::vector<std::pair<int,int>>a{{1,3},{2,4},{3,5},{0,7},{5,7}};std::sort(a.begin(),a.end(),[](auto x,auto y){return x.second!=y.second?x.second<y.second:x.first<y.first;});int count=0,last=-1000000000;for(auto [s,e]:a)if(s>=last){++count;last=e;}std::cout<<count<<'\n';}

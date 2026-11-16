#include <iostream>
#include <vector>
std::vector<int> sortv(const std::vector<int>&a){if(a.size()<2)return a;auto m=a.size()/2;std::vector<int>l(a.begin(),a.begin()+m),r(a.begin()+m,a.end());l=sortv(l);r=sortv(r);std::vector<int>o;std::size_t i=0,j=0;while(i<l.size()&&j<r.size())o.push_back(l[i]<=r[j]?l[i++]:r[j++]);while(i<l.size())o.push_back(l[i++]);while(j<r.size())o.push_back(r[j++]);return o;}
int main(){auto a=sortv({5,2,4,6,1,3});for(std::size_t i=0;i<a.size();++i)std::cout<<(i?" ":"")<<a[i];std::cout<<'\n';}

#include <iostream>
#include <vector>
void sortv(std::vector<int>&a,int l,int r){if(l>=r)return;int p=a[l+(r-l)/2],i=l,j=r;while(i<=j){while(a[i]<p)++i;while(a[j]>p)--j;if(i<=j){std::swap(a[i],a[j]);++i;--j;}}if(l<j)sortv(a,l,j);if(i<r)sortv(a,i,r);}
int main(){std::vector<int>a{4,2,4,1,9,2,5};sortv(a,0,static_cast<int>(a.size())-1);for(std::size_t i=0;i<a.size();++i)std::cout<<(i?" ":"")<<a[i];std::cout<<'\n';}

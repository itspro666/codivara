#include <iostream>
#include <vector>
int main() { std::vector<int> a{1,2,4,6,10}; int target=10, l=0, r=static_cast<int>(a.size())-1, x=-1, y=-1; while(l<r){int s=a[l]+a[r]; if(s==target){x=l;y=r;break;} if(s<target)++l;else --r;} std::cout<<x<<' '<<y<<'\n'; }

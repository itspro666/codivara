#include <functional>
#include <iostream>
#include <queue>
int main(){std::priority_queue<int>q;for(int x:{4,1,9,2,8,5,3})q.push(x);for(int i=0;i<3;++i){if(i)std::cout<<' ';std::cout<<q.top();q.pop();}std::cout<<'\n';}

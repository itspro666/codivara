#include <iostream>
#include <numeric>
#include <set>
#include <vector>
struct DSU{std::vector<int>p,s;DSU(int n):p(n),s(n,1){std::iota(p.begin(),p.end(),0);}int find(int x){return p[x]==x?x:p[x]=find(p[x]);}void join(int a,int b){a=find(a);b=find(b);if(a==b)return;if(s[a]<s[b])std::swap(a,b);p[b]=a;s[a]+=s[b];}};int main(){DSU d(5);d.join(0,1);d.join(1,2);d.join(3,4);std::cout<<(d.find(0)==d.find(2)?"YES":"NO")<<'\n';std::set<int>r;for(int i=0;i<5;i++)r.insert(d.find(i));std::cout<<r.size()<<'\n';}

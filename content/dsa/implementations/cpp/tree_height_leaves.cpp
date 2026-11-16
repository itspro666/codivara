#include <algorithm>
#include <iostream>
struct N{int v;N*l=nullptr,*r=nullptr;N(int x):v(x){}};int height(N*n){return n?1+std::max(height(n->l),height(n->r)):0;}int leaves(N*n){return !n?0:(!n->l&&!n->r?1:leaves(n->l)+leaves(n->r));}int main(){N a(1),b(2),c(3),d(4),e(5);a.l=&b;a.r=&c;b.l=&d;b.r=&e;std::cout<<height(&a)<<' '<<leaves(&a)<<'\n';}

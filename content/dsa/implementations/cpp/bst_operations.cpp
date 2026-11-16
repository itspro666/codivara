#include <iostream>
#include <memory>
#include <vector>
struct N{int v;std::unique_ptr<N>l,r;explicit N(int x):v(x){}};
void add(std::unique_ptr<N>&n,int v){if(!n)n=std::make_unique<N>(v);else if(v<n->v)add(n->l,v);else if(v>n->v)add(n->r,v);}
void walk(const N*n,std::vector<int>&o){if(!n)return;walk(n->l.get(),o);o.push_back(n->v);walk(n->r.get(),o);}
bool has(const N*n,int v){while(n){if(v==n->v)return true;n=v<n->v?n->l.get():n->r.get();}return false;}
int main(){std::unique_ptr<N>root;for(int v:{5,3,7,2,4,6,8})add(root,v);std::vector<int>o;walk(root.get(),o);for(std::size_t i=0;i<o.size();++i)std::cout<<(i?" ":"")<<o[i];std::cout<<'\n'<<(has(root.get(),6)?"true":"false")<<'\n';}

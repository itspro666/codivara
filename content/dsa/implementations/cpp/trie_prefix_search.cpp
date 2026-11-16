#include <iostream>
#include <map>
#include <memory>
#include <string>
struct N{std::map<char,std::unique_ptr<N>>c;bool end=false;};
N root;
void add(const std::string&w){N*n=&root;for(char x:w){if(!n->c[x])n->c[x]=std::make_unique<N>();n=n->c[x].get();}n->end=true;}
N*walk(const std::string&w){N*n=&root;for(char x:w){auto it=n->c.find(x);if(it==n->c.end())return nullptr;n=it->second.get();}return n;}
int main(){for(std::string w:{"cat","car","dog"})add(w);N*a=walk("cat"),*b=walk("cap");std::cout<<(a&&a->end?"YES":"NO")<<'\n'<<(b&&b->end?"YES":"NO")<<'\n'<<(walk("ca")?"YES":"NO")<<'\n';}

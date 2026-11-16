#include <iostream>
#include <map>
#include <string>
int main(){std::map<char,int>m;for(char c:std::string("banana"))++m[c];for(auto [c,n]:m)std::cout<<c<<':'<<n<<'\n';}

#include <iostream>
#include <map>
#include <string>
int main(){std::map<std::string,int> c;for(const std::string w:{"banana","apple","banana"})++c[w];for(const auto&[w,n]:c)std::cout<<w<<':'<<n<<'\n';}

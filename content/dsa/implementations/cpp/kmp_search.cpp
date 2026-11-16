#include <iostream>
#include <string>
#include <vector>
int main(){std::string t="ababcabcabababd",p="ababd";std::vector<int>pi(p.size());for(int i=1,j=0;i<(int)p.size();++i){while(j&&p[i]!=p[j])j=pi[j-1];if(p[i]==p[j])++j;pi[i]=j;}int found=-1;for(int i=0,j=0;i<(int)t.size();++i){while(j&&t[i]!=p[j])j=pi[j-1];if(t[i]==p[j])++j;if(j==(int)p.size()){found=i-j+1;break;}}std::cout<<found<<'\n';}

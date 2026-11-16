#include <iostream>
int main(){int n=4,pairs=0;for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)++pairs;std::cout<<"n="<<n<<" linear="<<n<<" pairwise="<<pairs<<'\n';}

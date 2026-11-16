#include <iostream>
#include <vector>
int solve(int r,int n,std::vector<bool>&c,std::vector<bool>&d,std::vector<bool>&u){if(r==n)return 1;int total=0;for(int col=0;col<n;++col){int a=r-col+n-1,b=r+col;if(c[col]||d[a]||u[b])continue;c[col]=d[a]=u[b]=true;total+=solve(r+1,n,c,d,u);c[col]=d[a]=u[b]=false;}return total;}
int main(){int n=4;std::vector<bool>c(n),d(2*n-1),u(2*n-1);std::cout<<solve(0,n,c,d,u)<<'\n';}

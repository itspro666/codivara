#include <algorithm>
#include <iostream>
#include <vector>
int main(){int amount=11;std::vector<int>dp(amount+1,amount+1);dp[0]=0;for(int coin:{1,5,7})for(int v=coin;v<=amount;++v)dp[v]=std::min(dp[v],dp[v-coin]+1);std::cout<<(dp[amount]<=amount?dp[amount]:-1)<<'\n';}

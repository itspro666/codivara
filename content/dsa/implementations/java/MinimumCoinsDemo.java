import java.util.Arrays;
public class MinimumCoinsDemo { public static void main(String[] args) { int amount=11; int[] dp=new int[amount+1]; Arrays.fill(dp,amount+1); dp[0]=0; for(int coin:new int[]{1,5,7}) for(int v=coin;v<=amount;v++) dp[v]=Math.min(dp[v],dp[v-coin]+1); System.out.println(dp[amount]<=amount?dp[amount]:-1); } }

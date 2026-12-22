class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float("inf")]*(amount+1)
        dp[0] = 0

        for am in range(1,amount+1):

            # we need to check for each coin and take the best
            for coin in coins:
                if coin <= am:
                    dp[am] = min(dp[am],1+dp[am-coin])
        
        return dp[amount] if dp[amount] != float("inf") else -1

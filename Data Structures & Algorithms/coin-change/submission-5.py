class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        # Dp for min number of coins
        dp    = [float("inf")]*(amount+1)
        dp[0] = 0

        for i in range(1,amount+1):

            min_coins = float("inf")
            
            for coin in coins:
                if coin > i:
                    continue
                
                if coin == i:
                    min_coins = 1
                    break
                
                min_coins = min(min_coins, 1+ dp[i-coin])

            dp[i] = min_coins  

        print(dp)   

        return dp[amount] if dp[amount] != float("inf") else -1 


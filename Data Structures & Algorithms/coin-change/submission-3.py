class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        # At every step i take a coin -> return 1 + best of all the rem amount
        # best of that step by taking every coin at that step

        dp = {}

        def rec(rem):
            if rem == 0: # no of coins required
                return 0
            
            if rem < 0: # impossible
                return float("inf")
            
            if rem in dp:
                return dp[rem]
            
            best = float("inf")
            for coin in coins:
                best = min(best, 1+ rec(rem-coin))
            
            dp[rem] = best
            return best
        
        res = rec(amount)

        
        return -1 if res == float("inf") else res
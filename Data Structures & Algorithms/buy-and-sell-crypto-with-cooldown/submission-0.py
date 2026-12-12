"""
At every point we can either buy, sell or cooldown
-> This is just a decision tree and we can just use DFS
Plain is brute force so if we use cache then it works!

Buy and Sell needs to alternate since we can own only one coin at most!
"""
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        dp = {}

        def dfs(index,buy):

            # base case:
            if index > len(prices)-1:
                return 0
            
            # Check in the dp:
            if (index,buy) in dp:
                return dp[(index,buy)]
            
            # if buy: either buy or cooldown
            if buy:

                # buy
                profit1 = dfs(index+1,not buy) - prices[index]
                
                # cooldown
                profit2 = dfs(index+1,buy)

                # profit
                profit = max(profit1,profit2)


            # if sell : either sell or cooldown
            else:

                # sell
                profit1 = prices[index] + dfs(index+2,not buy)

                # cooldown
                profit2 = dfs(index+1,buy)

                # profit
                profit = max(profit1,profit2)

            dp[(index,buy)] = profit

            return dp[(index,buy)]

            
        
        return dfs(0,True)
            

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        cache = {}

        def dfs(index, buy) -> int:

            # Base case:
            if index > len(prices)-1:
                return 0
            
            # check cache
            if (index,buy) in cache:
                return cache[(index,buy)]

            if buy == True:

                # I can buy -> decrease by price + sell later 
                profit1 = -prices[index] + dfs(index+1,buy = False)

                # I can cooldown -> buy later
                profit2 = dfs(index+1,buy = True)
            
            else:

                # I can sell -> increase by price + cooldown + buy later
                profit1 = prices[index] + dfs(index+2,buy = True)

                # I can cooldown and sell later
                profit2 = dfs(index+1,buy = False)
            
            profit = max(profit1, profit2)
            cache[(index,buy)] = profit

            return profit
        
        return dfs(0,True)


            




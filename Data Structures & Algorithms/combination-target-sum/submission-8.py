"""
Optimized: 
At every state : We can add any of the given number and check
if any number addition increases the total then there is no need to add all the numbers greater than it!
"""
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        nums.sort()
        res = []
        path = []

        def dfs(i,total):
            if total == target:
                res.append(path.copy())
                return
            
            for j in range(i,len(nums)):
                
                # No need to check for other numbers
                if total+nums[j] > target:
                    return

                path.append(nums[j])
                dfs(j,total+nums[j])
                path.pop()
        
        dfs(0,0)
        return res

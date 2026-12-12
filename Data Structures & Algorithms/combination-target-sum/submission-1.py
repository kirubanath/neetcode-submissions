"""
Just extend the same idea as earlier:
instead of use once or not use..we can keep using any number of times!
"""
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []

        def dfs(index,total):
            
            # base case 1:
            if index > len(nums)-1:
                if total ==target:
                    res.append(path)
                return
            
            # base case 2:
            if total > target:
                return
            
            # base case 3:
            if total ==target:
                res.append(path.copy())
                return
            
            path.append(nums[index])
            dfs(index,total+nums[index])

            path.pop()
            dfs(index+1,total)
        
        dfs(0,0)
        return res

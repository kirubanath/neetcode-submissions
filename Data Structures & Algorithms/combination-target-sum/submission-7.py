class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        nums.sort()

        res  = []
        path = []

        def dfs(i,total):
            if total == target:
                res.append(path.copy())
                return
            
            if i > len(nums)-1 or total > target:
                return
            
            path.append(nums[i])
            dfs(i,total+nums[i])

            path.pop()
            dfs(i+1,total)
        
        dfs(0,0)
        return res
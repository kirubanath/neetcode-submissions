class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        path = []

        def dfs(index,prev_total):
            
            # Base case 1:
            if prev_total == target:
                res.append(path.copy())
                return
            
            # Base case 2:
            if index > len(nums)-1 or prev_total > target:
                return
            
            # Add the same number
            path.append(nums[index])
            dfs(index,prev_total+nums[index])

            path.pop()
            dfs(index+1,prev_total)
        
        dfs(0,0)
        return res
            

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n  = len(nums)
        dp = [False]*n
        dp[-1] = True

        for i in range(n-2,-1,-1):
            
            max_jump = nums[i]

            if not max_jump:
                continue
            
            if i+max_jump >= n-1:
                dp[i] = True
                continue
            
            for j in reversed(range(1,max_jump+1)):
                if dp[i+j]:
                    dp[i] = True
                    break
        return dp[0]
                


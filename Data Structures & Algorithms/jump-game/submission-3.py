"""
At every index jusy check whats the farthest we can reach and move forward only if we can move!
"""
class Solution:
    def canJump(self, nums: List[int]) -> bool:

        farthest = 0
        n = len(nums)

        for i in range(len(nums)):
            if farthest == n-1: # we can reach the end!
                return True

            if i > farthest: # we could never come here!
                return False
            
            farthest = max(farthest, i+nums[i])
        
        return farthest >= n-1

        
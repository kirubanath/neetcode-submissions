class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        farthest = nums[0]

        for i in range(1,len(nums)):

            # Can i even reach this point?
            if i > farthest:
                return False
            
            # Get the new farthest:
            farthest = max(farthest, i+nums[i])
        
        return farthest >= len(nums)-1


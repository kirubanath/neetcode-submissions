class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        max_sum = nums[0]
        prev_sum = nums[0]

        for i in range(1,len(nums)):
            num = nums[i]

            # Reset the prev sum if needed:
            if prev_sum < 0:
                prev_sum = 0
            
            prev_sum += num
            max_sum = max(max_sum,prev_sum)
        
        return max_sum
            
"""
Go through the array, keep adding the new elem, calculate the sum and update max sum

the moment the running sum goes to zero or less reset the cur sum 
"""
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = nums[0]
        cur_sum = nums[0]

        for i in range(1,len(nums)):
            # if we go less than 0 reset
            if cur_sum < 0:
                cur_sum = 0
            
            cur_sum += nums[i]
            max_sum = max(cur_sum,max_sum)

            
        
        return max_sum
        
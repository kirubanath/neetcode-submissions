class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_count = 1 if nums[0] == 1 else 0
        count = max_count
        for i in range(1,len(nums)):
            if nums[i] == 1:
                count+=1
                max_count = max(max_count, count)
            else:
                count = 0
        
        return max_count


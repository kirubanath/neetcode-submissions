import random
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        while True:
            num = random.choice(nums)
            if nums.count(num) > len(nums)//2:
                return num
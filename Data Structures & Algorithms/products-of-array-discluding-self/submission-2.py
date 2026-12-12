class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        forward = [1 for _ in range(len(nums))]
        backward = [1 for _ in range(len(nums))]

        for i in range(1, len(nums)):

            forward[i] = forward[i-1]*nums[i-1]
        
        for i in range(len(nums)-2,-1,-1):
            backward[i] = backward[i+1]*nums[i+1]
        
        out = [1 for _ in range(len(nums))]

        for i in range(len(nums)):
            out[i] = forward[i]*backward[i]
        
        return out
    
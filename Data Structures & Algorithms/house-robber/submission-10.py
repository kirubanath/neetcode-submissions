class Solution:
    def rob(self, nums: List[int]) -> int:
        
        prev2 = 0
        prev1 = 0

        for n in nums:
            rob  = n + prev2
            drob = prev1

            cur = max(rob,drob)
            prev1,prev2 = cur,prev1
        
        return cur
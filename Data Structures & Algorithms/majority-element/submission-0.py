class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        mp = Counter(nums)
        target = len(nums)//2
        for n in mp:
            if mp[n] > target:
                return n
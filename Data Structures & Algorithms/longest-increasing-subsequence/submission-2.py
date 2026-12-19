class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        # we come from the back
        # at evey index : LIS starting from that index
        # overall max
        n= len(nums)
        dp = [1]*n
        max_len = 1
        for i in range(n-2,-1,-1):
            for j in range(i+1,n):
                if nums[i] < nums[j]:
                    dp[i] = max(dp[i],1+dp[j])
            max_len = max(max_len,dp[i])
        
        return max_len
        